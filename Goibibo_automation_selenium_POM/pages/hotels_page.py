from __future__ import annotations

import time

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class HotelsPage(BasePage):
    POPUP_CLOSE_BUTTONS = [
        (By.CSS_SELECTOR, ".icClose"),
        (By.CSS_SELECTOR, "[class*='Close']"),
        (By.XPATH, "//button[contains(@aria-label,'close') or contains(@aria-label,'Close')]"),
    ]

    SORT_OR_FILTER = (
        By.XPATH,
        "//*[not(ancestor::footer) and ("
        "contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'sort by') "
        "or contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'popular filters'))]",
    )

    FILTER_OPTIONS = [
        (
            By.XPATH,
            "(//*[not(ancestor::footer) and (contains(text(),'Free Cancellation') "
            "or contains(text(),'Breakfast') or contains(text(),'4') and contains(text(),'Star'))])[1]",
        ),
        (By.XPATH, "(//input[@type='checkbox' and not(@disabled) and not(ancestor::footer)])[1]"),
        (
            By.XPATH,
            "(//*[not(ancestor::footer) and (contains(text(),'Filter') or contains(text(),'Sort'))])[1]",
        ),
    ]

    HOTEL_LINKS = [
        (
            By.XPATH,
            "//a[@href and contains(@href,'/hotels-international/') "
            "and not(contains(@href,'/g-')) "
            "and not(contains(@href,'country')) "
            "and not(contains(@href,'hotels-in-')) "
            "and not(contains(@href,'best-hotels'))]",
        ),
        (
            By.XPATH,
            "//a[@href and contains(@href,'/hotels/') "
            "and not(contains(@href,'/hotels/?')) "
            "and not(@href='https://www.goibibo.com/hotels/') "
            "and not(@href='https://www.goibibo.com/hotels') "
            "and not(@href='/hotels/') and not(@href='/hotels')]",
        ),
        (
            By.XPATH,
            "//*[contains(@class,'HotelCard') or contains(@class,'hotelCard') "
            "or contains(@class,'HotelCardstyles') or contains(@class,'SearchBlockUI') "
            "or contains(@class,'PropertyCard')]",
        ),
    ]

    def close_hotel_popups(self) -> None:
        for locator in self.POPUP_CLOSE_BUTTONS:
            try:
                element = WebDriverWait(self.driver, 4).until(EC.element_to_be_clickable(locator))
                element.click()
            except TimeoutException:
                continue
            except Exception:
                continue

    def apply_filters(self) -> None:
        self._assert_not_on_hotels_landing_faq()
        self.driver.execute_script("window.scrollTo(0, 0);")

        for _ in range(6):
            for locator in self.FILTER_OPTIONS:
                for element in self.driver.find_elements(*locator):
                    if not self._is_usable_filter_element(element):
                        continue
                    self.driver.execute_script(
                        "arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});",
                        element,
                    )
                    try:
                        element.click()
                    except Exception:
                        self.javascript_click(element)
                    time.sleep(1)
                    return

            if self._has_hotel_result_on_page():
                return

            self.driver.execute_script("window.scrollBy(0, Math.floor(window.innerHeight * 0.6));")
            time.sleep(1)

        assert self._has_hotel_result_on_page(), \
            "Hotel results were not visible after search, so filters could not be applied"

    def click_first_hotel(self) -> None:
        self._assert_not_on_hotels_landing_faq()
        before_handles = set(self.driver.window_handles)
        before_url = self.driver.current_url

        hotel = self._find_first_hotel()
        href = self._hotel_href(hotel)

        assert href, \
            f"First hotel link did not expose an href. title='{self.driver.title}', url='{before_url}'"

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});",
            hotel,
        )

        try:
            hotel.click()
        except Exception:
            self.javascript_click(hotel)

        try:
            WebDriverWait(self.driver, 20).until(
                lambda driver: len(driver.window_handles) > len(before_handles)
                or driver.current_url != before_url
            )
        except TimeoutException:
            self.driver.get(href)

        if len(self.driver.window_handles) == len(before_handles) and self.driver.current_url == before_url:
            self.driver.get(href)

        assert self._opened_hotel_detail(before_url), (
            "Hotel detail page was not opened after selecting the first hotel. "
            f"title='{self.driver.title}', url='{self.driver.current_url}'"
        )

    def _find_first_hotel(self):
        WebDriverWait(self.driver, 25).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )

        for _ in range(10):
            for locator in self.HOTEL_LINKS:
                elements = self.driver.find_elements(*locator)

                for element in elements:
                    candidate = self._clickable_hotel_element(element)
                    if candidate is not None:
                        return candidate

            self.driver.execute_script("window.scrollBy(0, Math.floor(window.innerHeight * 0.75));")
            time.sleep(1)

        assert False, (
            "No clickable hotel result was found. "
            "Make sure the search results page is open before selecting the first hotel. "
            f"title='{self.driver.title}', url='{self.driver.current_url}'"
        )

    def _clickable_hotel_element(self, element):
        if not element.is_displayed():
            return None

        if self._is_hotel_detail_href(self._hotel_href(element)):
            return element

        for xpath in (".//a[@href]", "./ancestor::a[@href][1]"):
            try:
                linked_element = element.find_element(By.XPATH, xpath)
                if linked_element.is_displayed() and self._is_hotel_detail_href(self._hotel_href(linked_element)):
                    return linked_element
            except Exception:
                continue

        return None

    def _is_hotel_detail_href(self, href: str | None) -> bool:
        if not href:
            return False

        href_lower = href.lower()
        blocked_parts = (
            "/g-",
            "g-country",
            "country-",
            "hotels-in-",
            "best-hotels",
            "hotel.html",
        )
        blocked_exact = (
            "https://www.goibibo.com/hotels",
            "https://www.goibibo.com/hotels/",
        )
        if href_lower.rstrip("/") in blocked_exact:
            return False
        if any(part in href_lower for part in blocked_parts):
            return False

        return "/hotels-international/" in href_lower or "/hotels/" in href_lower

    def _hotel_href(self, element) -> str | None:
        href = element.get_attribute("href")
        if href:
            return href

        for xpath in (".//a[@href]", "./ancestor::a[@href][1]"):
            try:
                linked_element = element.find_element(By.XPATH, xpath)
                href = linked_element.get_attribute("href")
                if href:
                    return href
            except Exception:
                continue

        return None

    def _opened_hotel_detail(self, before_url: str) -> bool:
        if len(self.driver.window_handles) > 1:
            return True

        current_url = self.driver.current_url.rstrip("/")
        return current_url != before_url.rstrip("/") and self._is_hotel_detail_href(current_url)

    def _is_usable_filter_element(self, element) -> bool:
        try:
            if not element.is_displayed() or not element.is_enabled():
                return False
            return self.driver.execute_script(
                "const r = arguments[0].getBoundingClientRect();"
                "return r.width > 5 && r.height > 5 && r.top > -50;",
                element,
            )
        except Exception:
            return False

    def _has_hotel_result_on_page(self) -> bool:
        for locator in self.HOTEL_LINKS:
            for element in self.driver.find_elements(*locator):
                if self._clickable_hotel_element(element) is not None:
                    return True
        return False

    def _assert_not_on_hotels_landing_faq(self) -> None:
        current_url = self.driver.current_url.lower().rstrip("/")

        assert current_url != "https://www.goibibo.com/hotels", (
            "Hotels search results are not open. The browser is still on the Hotels landing/FAQ page. "
            "Enter a city and click Search before applying filters or selecting a hotel."
        )
