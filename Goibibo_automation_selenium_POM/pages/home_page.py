from __future__ import annotations

import time

from selenium.common.exceptions import TimeoutException
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class HomePage(BasePage):
    HOTELS_MENU = (By.XPATH, "//a[contains(@href,'/hotels') or .//*[normalize-space()='Hotels']]")
    CITY_INPUT = (
        By.XPATH,
        "//input[contains(@placeholder,'City') or contains(@placeholder,'city') "
        "or contains(@placeholder,'Area') or contains(@placeholder,'Hotel') "
        "or contains(@placeholder,'Destination') or contains(@placeholder,'Where')]",
    )
    CITY_FIELD_CANDIDATES = [
        CITY_INPUT,
        (By.XPATH, "//*[contains(translate(.,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'area, landmark or property name')]"),
        (By.XPATH, "//*[contains(translate(.,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'where to')]"),
        (By.XPATH, "//*[contains(@data-cy,'destination') or contains(@data-cy,'location')]"),
        (By.XPATH, "//*[contains(translate(.,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'where do you want to stay')]"),
        (By.XPATH, "//*[contains(translate(.,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'city, area or hotel')]"),
    ]
    SEARCH_BUTTON = (
        By.XPATH,
        "//button[contains(translate(.,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'search')]"
        " | //*[@role='button' and contains(translate(.,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'search')]",
    )
    RESULTS_SIGNAL = (
        By.XPATH,
        "//*[not(ancestor::footer) and ("
        "contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'sort by') "
        "or contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'popular filters'))]",
    )

    def click_hotels_menu(self) -> None:
        self.click(self.HOTELS_MENU)

    def enter_city(self, city: str = "Kolkata") -> None:
        self._open_destination_picker()
        self._type_destination(city)

    def click_search_hotels(self) -> None:
        before_url = self.driver.current_url
        self._submit_search()
        self._wait_for_results_page(before_url)

    def search_hotels_by_city(self, city: str = "Kolkata") -> None:
        before_url = self.driver.current_url
        self._open_destination_picker()
        self._type_destination(city)
        self._choose_first_city_suggestion(city)
        self._submit_search()
        self._wait_for_results_page(before_url)

    def click_phuket_destination(self) -> None:
        self.search_hotels_by_city("Kolkata")

    def _open_destination_picker(self) -> None:
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(1)

        for locator in self.CITY_FIELD_CANDIDATES:
            try:
                element = WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(locator))
                if not self._is_search_form_element(element):
                    continue
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});",
                    element,
                )
                try:
                    element.click()
                except Exception:
                    self.javascript_click(element)
                return
            except TimeoutException:
                continue
            except Exception:
                continue

        assert False, \
            f"Destination field was not found. title='{self.driver.title}', url='{self.driver.current_url}'"

    def _is_search_form_element(self, element) -> bool:
        try:
            return self.driver.execute_script(
                "const r = arguments[0].getBoundingClientRect();"
                "return r.top >= 0 && r.top < Math.max(650, window.innerHeight * 0.75) "
                "&& r.width > 20 && r.height > 5;",
                element,
            )
        except Exception:
            return False

    def _type_destination(self, city: str) -> None:
        try:
            input_element = WebDriverWait(self.driver, 8).until(EC.element_to_be_clickable(self.CITY_INPUT))
            input_element.clear()
            input_element.send_keys(city)
        except Exception:
            active = self.driver.switch_to.active_element
            active.send_keys(Keys.CONTROL, "a")
            active.send_keys(city)

    def _choose_first_city_suggestion(self, city: str) -> None:
        city_lower = city.lower()
        suggestion_locators = [
            (
                By.XPATH,
                "(//*[not(self::a) and not(ancestor::footer) "
                "and (self::li or @role='option' or contains(@class,'suggest') "
                "or contains(@class,'Suggest') or contains(@class,'AutoSuggest')) "
                f"and contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'{city_lower}')])[1]",
            ),
            (
                By.XPATH,
                "(//*[not(self::a) and not(ancestor::footer) "
                "and contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'"
                f"{city_lower}')])[1]",
            ),
        ]

        for locator in suggestion_locators:
            try:
                suggestion = WebDriverWait(self.driver, 8).until(EC.element_to_be_clickable(locator))
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});",
                    suggestion,
                )
                try:
                    suggestion.click()
                except Exception:
                    self.javascript_click(suggestion)
                time.sleep(1)
                return
            except TimeoutException:
                continue

        self.driver.switch_to.active_element.send_keys(Keys.ENTER)

        time.sleep(1)

    def _submit_search(self) -> None:
        for _ in range(2):
            self.driver.execute_script("window.scrollTo(0, 0);")
            time.sleep(1)
            for search_button in self.driver.find_elements(*self.SEARCH_BUTTON):
                if not search_button.is_displayed() or not search_button.is_enabled():
                    continue
                if not self._is_search_form_element(search_button):
                    continue
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});",
                    search_button,
                )
                try:
                    search_button.click()
                except Exception:
                    self.javascript_click(search_button)
                return

        try:
            search_button = WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(self.SEARCH_BUTTON))
            try:
                search_button.click()
            except Exception:
                self.javascript_click(search_button)
        except TimeoutException:
            self.driver.switch_to.active_element.send_keys(Keys.ENTER)

    def _wait_for_results_page(self, before_url: str | None = None) -> None:
        WebDriverWait(self.driver, 25).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )
        WebDriverWait(self.driver, 25).until(
            lambda driver: self._is_results_url(driver.current_url, before_url)
            or "hotels - goibibo" in driver.title.lower()
            or "kolkata hotels" in driver.title.lower()
            or self._has_results_controls()
        )

    def _has_results_controls(self) -> bool:
        if self._is_hotels_landing_url(self.driver.current_url):
            return False
        return any(element.is_displayed() for element in self.driver.find_elements(*self.RESULTS_SIGNAL))

    def _is_results_url(self, url: str, before_url: str | None = None) -> bool:
        url = url.lower()
        blocked_parts = ("g-country", "/g-", "hotels-in-", "best-hotels")
        if any(part in url for part in blocked_parts):
            return False
        if self._is_hotels_landing_url(url):
            return False
        if before_url and url.rstrip("/") == before_url.lower().rstrip("/"):
            return False
        return "goibibo.com" in url and "hotel" in url

    def _is_hotels_landing_url(self, url: str) -> bool:
        return url.lower().rstrip("/") == "https://www.goibibo.com/hotels"
