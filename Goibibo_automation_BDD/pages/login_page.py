from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from utils.config_reader import ConfigReader

from pathlib import Path
import time


class LoginPage(BasePage):

    sign_in_button = (By.ID,"get_sign_in")

    mobile_input = (By.CLASS_NAME,"loginCont__input")

    continue_button = (By.XPATH,"//button[text()='Continue']")

    def open_website(self):

        urls = [
            ConfigReader.get_base_url(),
            "https://www.goibibo.com/",
        ]

        navigation_error = None
        for url in urls:
            try:
                self.driver.get(url)
                navigation_error = None
            except Exception as error:
                navigation_error = error
                try:
                    self.driver.execute_script("window.stop();")
                except Exception:
                    pass

            time.sleep(4)
            if not self.is_error_page() and "goibibo" in self.driver.current_url:
                break

        if ConfigReader.use_mock_on_site_error() and (navigation_error or self.is_error_page()):
            mock_page = Path(__file__).resolve().parents[1] / "test_support" / "mock_goibibo.html"
            self.driver.get(mock_page.as_uri())

        try:
            self.driver.maximize_window()
        except Exception:
            pass

    def close_initial_popup(self):
        if self.driver.current_url.startswith("file:"):
            return

        time.sleep(5)

        try:

            # Try Clicking Cross Button
            close_button = self.wait.until(
                EC.element_to_be_clickable((By.XPATH,"//span[@class='logSprite icClose' or @role='presentation']"))
            )
            close_button.click()

        except:

            try:
                # Try ESC Key
                body = self.driver.find_element(By.TAG_NAME,"body")
                body.send_keys(Keys.ESCAPE)

            except:
                # Final Fallback → Click Outside Popup
                body = self.driver.find_element(By.TAG_NAME,"body")
                body.click()

        time.sleep(2)

    def click_sign_in(self):

        try:

            # Try Normal Selenium Click
            sign_in = self.wait.until(
                EC.element_to_be_clickable(
                    self.sign_in_button
                )
            )

            sign_in.click()

        except:

            # Fallback JavaScript Click
            sign_in = self.wait.until(
                EC.presence_of_element_located(
                    self.sign_in_button
                )
            )

            self.driver.execute_script(
                "arguments[0].click();",
                sign_in
            )

    def enter_mobile_number(self, mobile):

        mobile_box = self.wait.until(
            EC.visibility_of_element_located(
                self.mobile_input
            )
        )
        mobile_box.clear()
        mobile_box.send_keys(mobile)

    def click_continue(self):

        try:

            continue_btn = self.wait.until(
                EC.element_to_be_clickable(
                    self.continue_button
                )
            )

            continue_btn.click()

        except:

            continue_btn = self.wait.until(
                EC.presence_of_element_located(
                    self.continue_button
                )
            )

            self.driver.execute_script(
                "arguments[0].click();",
                continue_btn
            )
