from __future__ import annotations

from selenium.common.exceptions import TimeoutException
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://www.goibibo.com/"
    HOTEL_URL = "https://www.goibibo.com/hotels/"
    HOTELS_MENU = (By.XPATH, "//a[contains(@href,'/hotels') or .//*[normalize-space()='Hotels'] or normalize-space()='Hotels']")

    POPUP_CLOSE_CANDIDATES = [
        (By.CSS_SELECTOR, "span.logSprite.icClose"),
        (By.CSS_SELECTOR, ".icClose"),
        (By.CSS_SELECTOR, "[data-cy='closeModal']"),
        (By.XPATH, "//span[contains(@class,'close') or contains(@class,'Close')]"),
    ]

    def open_website(self) -> None:
        assert self._load_usable_page(self.URL), (
            f"Goibibo returned a blank 200 - OK page. title='{self.driver.title}', url='{self.driver.current_url}'"
        )

    def open_hotels_page(self) -> None:
        if self._load_usable_page(self.HOTEL_URL):
            self.driver.execute_script("window.scrollTo(0, 0);")
            return

        assert self._load_usable_page(self.URL), (
            f"Goibibo homepage did not load while opening Hotels. title='{self.driver.title}', url='{self.driver.current_url}'"
        )
        hotels_menu = WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable(self.HOTELS_MENU))
        try:
            hotels_menu.click()
        except Exception:
            self.javascript_click(hotels_menu)
        WebDriverWait(self.driver, 20).until(
            lambda driver: "hotel" in driver.current_url.lower() and not self._blank_ok_response_visible()
        )
        self.driver.execute_script("window.scrollTo(0, 0);")

    def close_initial_popup(self) -> bool:
        for locator in self.POPUP_CLOSE_CANDIDATES:
            try:
                element = WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(locator))
                element.click()
                return True
            except TimeoutException:
                continue
            except Exception:
                try:
                    self.javascript_click(self.driver.find_element(*locator))
                    return True
                except Exception:
                    continue

        ActionChains(self.driver).send_keys(Keys.ESCAPE).perform()
        if not self._login_modal_visible():
            return True

        try:
            self.driver.find_element(By.TAG_NAME, "body").click()
            return not self._login_modal_visible()
        except Exception:
            return False

    def _login_modal_visible(self) -> bool:
        modal_locators = [
            (By.CSS_SELECTOR, ".loginCont"),
            (By.CSS_SELECTOR, "[class*='Login']"),
            (By.XPATH, "//*[contains(text(),'Login') or contains(text(),'Sign up')]"),
        ]
        return any(self.is_visible(locator, timeout=2) for locator in modal_locators)

    def _load_usable_page(self, url: str) -> bool:
        for _ in range(3):
            try:
                self.driver.get(url)
            except TimeoutException:
                try:
                    self.driver.execute_script("window.stop();")
                except Exception:
                    pass
                continue
            WebDriverWait(self.driver, 20).until(
                lambda driver: driver.execute_script("return document.readyState") == "complete"
            )
            if not self._blank_ok_response_visible() and not self._browser_error_visible():
                return True
        return False

    def _blank_ok_response_visible(self) -> bool:
        try:
            body_text = self.driver.find_element(By.TAG_NAME, "body").text.strip()
        except Exception:
            return False
        return body_text == "200 - OK" and not self.driver.title.strip()

    def _browser_error_visible(self) -> bool:
        current_url = self.driver.current_url.lower()
        if current_url.startswith("chrome-error://"):
            return True
        try:
            body_text = self.driver.find_element(By.TAG_NAME, "body").text
        except Exception:
            return False
        return "this site can't be reached" in body_text.lower() or "err_http2_protocol_error" in body_text.lower()




