from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from utils.config_reader import ConfigReader

import time


class HotelsPage(BasePage):

    # Popup Locators
    skip_button = (
        By.XPATH,
        "//button[contains(text(),'SKIP')] | //span[contains(text(),'SKIP')]"
    )

    popup_close_button = (
        By.XPATH,
        "//span[contains(@class,'close')] | //div[contains(@class,'close')] | //button[contains(@class,'close')]"
    )

    body = (
        By.TAG_NAME,
        "body"
    )

    # Filter Locators
    free_breakfast_filter_locators = [
        (By.ID, "gitickbox-Free-Breakfast"),
        (By.XPATH, "//*[contains(normalize-space(),'Free Breakfast')]"),
    ]

    four_star_filter_locators = [
        (By.ID, "gitickbox-4-Star"),
        (By.XPATH, "//*[contains(normalize-space(),'4 Star') or contains(normalize-space(),'4-Star')]"),
    ]

    # Hotel Card Locator
    first_hotel_locators = [
        (By.XPATH, "(//a[contains(@href,'hotel') and string-length(normalize-space()) > 3])[1]"),
        (By.XPATH, "(//*[contains(@class,'HotelCard') or contains(@class,'hotelCard')]//a)[1]"),
        (By.XPATH, "(//div[contains(@class,'HotelCard') or contains(@class,'hotelCard')])[1]"),
    ]

    hotel_cards_locators = [
        (By.XPATH, "//div[contains(@class,'HotelCardContainer')]"),
        (By.XPATH, "//div[contains(@class,'HotelCard') or contains(@class,'hotelCard')]"),
        (By.XPATH, "//a[contains(@href,'hotel')]"),
    ]

    def close_hotel_popups(self):
        if self.driver.current_url.startswith("file:"):
            return

        # Popup 1: Flexible stay popup - click SKIP
        try:
            skip_btn = self.wait.until(
                EC.element_to_be_clickable(self.skip_button)
            )

            skip_btn.click()

        except:

            try:
                body_element = self.driver.find_element(*self.body)
                body_element.send_keys(Keys.ESCAPE)

            except:
                body_element = self.driver.find_element(*self.body)
                body_element.click()

        time.sleep(2)

        # Popup 2: Last minute savings popup - click cross
        try:
            close_btn = self.wait.until(
                EC.element_to_be_clickable(self.popup_close_button)
            )

            close_btn.click()

        except:

            try:
                body_element = self.driver.find_element(*self.body)
                body_element.send_keys(Keys.ESCAPE)

            except:
                body_element = self.driver.find_element(*self.body)
                body_element.click()

        time.sleep(2)

    def apply_filters(self):

        # Apply Free Breakfast filter
        try:
            self.click_first_available(self.free_breakfast_filter_locators, timeout=6)
            time.sleep(2)
        except:
            pass

        # Apply 4 Star filter
        try:
            self.click_first_available(self.four_star_filter_locators, timeout=6)
        except:
            pass
        time.sleep(3)

    def click_first_hotel(self):

        try:
            self.click_first_available(self.first_hotel_locators, timeout=12)
        except Exception:
            direct_hotel_url = ConfigReader.get_direct_hotel_url()
            if ConfigReader.use_direct_url_fallback() and direct_hotel_url:
                self.driver.get(direct_hotel_url)
                time.sleep(5)
                return
            raise

    def verify_hotels_displayed(self):

        hotels = []
        for locator in self.hotel_cards_locators:
            hotels = self.driver.find_elements(*locator)
            if hotels:
                break

        return len(hotels) > 0
