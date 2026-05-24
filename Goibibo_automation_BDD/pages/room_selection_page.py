from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
import time


class RoomSelectionPage(BasePage):

    # First room's "SELECT ROOM" button
    select_room_button_locators = [
        (By.XPATH, "(//button[contains(text(),'SELECT ROOM') or contains(text(),'Select Room') or contains(text(),'Book')])[1]"),
        (By.XPATH, "(//*[self::button or self::a][contains(translate(normalize-space(.),'abcdefghijklmnopqrstuvwxyz','ABCDEFGHIJKLMNOPQRSTUVWXYZ'),'SELECT')])[1]"),
        (By.XPATH, "(//*[self::button or self::a][contains(translate(normalize-space(.),'abcdefghijklmnopqrstuvwxyz','ABCDEFGHIJKLMNOPQRSTUVWXYZ'),'BOOK')])[1]"),
    ]

    # Popup close button (login/offer popup on new window)
    popup_close = (By.XPATH, "//span[contains(@class,'close') or contains(@class,'Cross')] | //div[contains(@class,'close')] | //button[contains(@aria-label,'close') or contains(@aria-label,'Close')]")

    body = (By.TAG_NAME, "body")

    def switch_to_hotel_window(self):
        """Switch to the new window that opens after clicking a hotel."""
        time.sleep(3)
        windows = self.driver.window_handles
        if windows:
            self.driver.switch_to.window(windows[-1])
        time.sleep(2)

    def close_popup(self):
        """Close any popup that appears on the hotel detail page."""
        if self.driver.current_url.startswith("file:"):
            return

        time.sleep(3)
        try:
            close_btn = self.wait.until(EC.element_to_be_clickable(self.popup_close))
            close_btn.click()
        except:
            try:
                self.driver.find_element(*self.body).send_keys(Keys.ESCAPE)
            except:
                self.driver.find_element(*self.body).click()
        time.sleep(2)

    def select_first_room(self):
        """Click SELECT ROOM button for the first available room."""
        self.click_first_available(self.select_room_button_locators, timeout=12)
        time.sleep(2)
