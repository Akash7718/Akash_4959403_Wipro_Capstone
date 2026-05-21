from __future__ import annotations

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver: WebDriver, timeout: int = 20) -> None:
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    def click(self, locator: tuple[str, str]) -> None:
        element = self.wait_for_clickable(locator)
        try:
            element.click()
        except Exception:
            self.javascript_click(element)

    def send_keys(self, locator: tuple[str, str], text: str, clear: bool = True) -> None:
        element = self.wait_for_visible(locator)
        if clear:
            element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple[str, str]) -> str:
        return self.wait_for_visible(locator).text

    def is_visible(self, locator: tuple[str, str], timeout: int | None = None) -> bool:
        try:
            WebDriverWait(self.driver, timeout or self.timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def wait_for_clickable(self, locator: tuple[str, str], timeout: int | None = None) -> WebElement:
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_for_visible(self, locator: tuple[str, str], timeout: int | None = None) -> WebElement:
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def javascript_click(self, element: WebElement) -> None:
        self.driver.execute_script("arguments[0].click();", element)

