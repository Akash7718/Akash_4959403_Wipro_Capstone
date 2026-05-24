from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from utils.config_reader import ConfigReader
import time


class HomePage(BasePage):

    hotels_menu_locators = [
        (By.XPATH, "//span[normalize-space()='Hotels']"),
        (By.XPATH, "//a[contains(@href,'hotels') or .//*[normalize-space()='Hotels']]"),
        (By.XPATH, "//*[normalize-space()='Hotels' and (self::span or self::p or self::div)]"),
    ]

    city_box_locators = [
        (By.XPATH, "//*[contains(normalize-space(),'Where') and contains(normalize-space(),'going')]"),
        (By.XPATH, "//*[contains(normalize-space(),'City') or contains(normalize-space(),'Area') or contains(normalize-space(),'Hotel')]"),
        (By.XPATH, "//input[contains(@placeholder,'City') or contains(@placeholder,'Where') or contains(@placeholder,'Hotel') or @type='text']"),
    ]

    city_input_locators = [
        (By.XPATH, "//input[contains(@placeholder,'City') or contains(@placeholder,'Where') or contains(@placeholder,'Hotel') or @type='text']"),
        (By.CSS_SELECTOR, "input[type='text']"),
    ]

    city_option_locators = [
        (By.XPATH, "(//li[not(contains(@style,'display: none'))])[1]"),
        (By.XPATH, "(//*[contains(@id,'downshift') and (self::li or self::div)])[1]"),
        (By.XPATH, "(//*[contains(text(),'Delhi') or contains(text(),'New Delhi')])[1]"),
    ]

    search_button_locators = [
        (By.XPATH, "//a[normalize-space()='SEARCH']"),
        (By.XPATH, "//button[normalize-space()='SEARCH' or contains(normalize-space(),'Search')]"),
        (By.XPATH, "//*[self::a or self::button][contains(translate(normalize-space(.),'abcdefghijklmnopqrstuvwxyz','ABCDEFGHIJKLMNOPQRSTUVWXYZ'),'SEARCH')]"),
    ]

    def click_hotels_menu(self):
        if "/hotels" not in self.driver.current_url:
            self.click_first_available(self.hotels_menu_locators)
        time.sleep(5)

    def enter_city(self):
        if self.driver.current_url.startswith("file:"):
            city_input = self.visible_first_available(self.city_input_locators)
            city_input.clear()
            city_input.send_keys("Delhi")
            self.click_first_available(self.city_option_locators, timeout=3)
            return

        if self.is_error_page() and ConfigReader.use_direct_url_fallback():
            self.driver.get(ConfigReader.get_direct_search_url())
            time.sleep(5)
            return

        try:
            self.click_first_available(self.city_box_locators)
        except Exception:
            if ConfigReader.use_direct_url_fallback():
                self.driver.get(ConfigReader.get_direct_search_url())
                time.sleep(5)
                return
            raise
        time.sleep(2)

        city_input = self.visible_first_available(self.city_input_locators)
        city_input.send_keys(Keys.CONTROL, "a")
        city_input.send_keys("Delhi")
        time.sleep(2)

        try:
            self.click_first_available(self.city_option_locators, timeout=5)
        except Exception:
            city_input.send_keys(Keys.ARROW_DOWN)
            city_input.send_keys(Keys.ENTER)
        time.sleep(1)

    # def select_dates(self):
    #     # Click Check-In field first
    #     checkin_field = self.wait.until(
    #         EC.element_to_be_clickable(
    #             (
    #                 By.XPATH,
    #                 "//div[contains(text(),'Check-in')]"
    #             )
    #         )
    #     )
    #
    #     self.driver.execute_script(
    #         "arguments[0].click();",
    #         checkin_field
    #     )
    #
    #     # Select Check-In date
    #     checkin_date = self.wait.until(
    #         EC.element_to_be_clickable(
    #             (
    #                 By.XPATH,
    #                 "(//span[text()='25'])[1]"
    #             )
    #         )
    #     )
    #
    #     self.driver.execute_script(
    #         "arguments[0].click();",
    #         checkin_date
    #     )
    #
    #     # Click Check-Out field
    #     checkout_field = self.wait.until(
    #         EC.element_to_be_clickable(
    #             (
    #                 By.XPATH,
    #                 "//div[contains(text(),'Check-out')]"
    #             )
    #         )
    #     )
    #
    #     self.driver.execute_script(
    #         "arguments[0].click();",
    #         checkout_field
    #     )
    #
    #     # Select Check-Out date
    #     checkout_date = self.wait.until(
    #         EC.element_to_be_clickable(
    #             (
    #                 By.XPATH,
    #                 "(//span[text()='28'])[1]"
    #             )
    #         )
    #     )
    #
    #     self.driver.execute_script(
    #         "arguments[0].click();",
    #         checkout_date
    #     )



    def click_search_hotels(self):
        if "hotels-in-delhi" in self.driver.current_url or self.driver.current_url.startswith("file:"):
            return

        try:
            self.click_first_available(self.search_button_locators)
        except Exception:
            if ConfigReader.use_direct_url_fallback():
                self.driver.get(ConfigReader.get_direct_search_url())
                time.sleep(5)
                return
            raise
