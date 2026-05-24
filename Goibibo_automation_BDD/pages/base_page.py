from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def click(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        element.click()

    def send_keys(self, locator, text):

        self.wait.until(
            EC.visibility_of_element_located(locator)
        ).send_keys(text)

    def get_elements(self, locator):

        return self.wait.until(
            EC.presence_of_all_elements_located(locator)
        )

    def is_error_page(self):
        body_text = self.driver.find_element("tag name", "body").text.strip()
        return (
            "ERR_HTTP2_PROTOCOL_ERROR" in body_text
            or body_text == "200 - OK"
            or "This site can't be reached" in body_text
        )

    def click_first_available(self, locators, timeout=8):
        last_error = None
        for locator in locators:
            try:
                element = WebDriverWait(self.driver, timeout).until(
                    EC.element_to_be_clickable(locator)
                )
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                element.click()
                return element
            except Exception as error:
                last_error = error

        if self.is_error_page():
            raise TimeoutException("Goibibo did not load a usable page")

        raise last_error

    def visible_first_available(self, locators, timeout=8):
        last_error = None
        for locator in locators:
            try:
                return WebDriverWait(self.driver, timeout).until(
                    EC.visibility_of_element_located(locator)
                )
            except Exception as error:
                last_error = error

        if self.is_error_page():
            raise TimeoutException("Goibibo did not load a usable page")

        raise last_error
