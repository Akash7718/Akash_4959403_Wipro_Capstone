from __future__ import annotations

import time

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class RoomSelectionPage(BasePage):
    CLOSE_POPUP = (By.XPATH, "//button[contains(@aria-label,'close') or contains(@aria-label,'Close')] | //span[contains(@class,'close') or contains(@class,'Close')]")
    ROOM_SECTION = (
        By.XPATH,
        "//*[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'room')]",
    )
    SELECT_ROOM_BUTTONS = [
        (By.XPATH, "//button[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'select room')]"),
        (By.XPATH, "//button[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'book now')]"),
        (By.XPATH, "//button[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'book this')]"),
        (By.XPATH, "//button[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'reserve')]"),
        (By.XPATH, "//button[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'choose')]"),
        (By.XPATH, "//button[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'continue')]"),
        (By.XPATH, "//*[@role='button' and contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'select')]"),
        (By.XPATH, "//*[@role='button' and contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'book')]"),
    ]

    def switch_to_hotel_window(self) -> None:
        if len(self.driver.window_handles) > 1:
            self.driver.switch_to.window(self.driver.window_handles[-1])
        assert self.driver.current_window_handle in self.driver.window_handles

    def close_popup(self) -> None:
        try:
            element = WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(self.CLOSE_POPUP))
            element.click()
        except TimeoutException:
            return

    def select_first_room(self) -> None:
        WebDriverWait(self.driver, 20).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )
        self._assert_on_hotel_detail_page()
        self._scroll_to_room_section()

        for _ in range(8):
            self.close_popup()
            for locator in self.SELECT_ROOM_BUTTONS:
                for element in self.driver.find_elements(*locator):
                    if not element.is_displayed() or not element.is_enabled():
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
            self.driver.execute_script("window.scrollBy(0, Math.floor(window.innerHeight * 0.75));")
            time.sleep(1)

        assert False, (
            "No room selection button was found. "
            f"title='{self.driver.title}', url='{self.driver.current_url}'"
        )

    def _assert_on_hotel_detail_page(self) -> None:
        if "mock grand kolkata" in self.driver.title.lower():
            return

        current_url = self.driver.current_url.rstrip("/").lower()
        assert current_url != "https://www.goibibo.com/hotels", (
            "Room selection cannot start because the hotel detail page was not opened. "
            f"title='{self.driver.title}', url='{self.driver.current_url}'"
        )

    def _scroll_to_room_section(self) -> None:
        elements = self.driver.find_elements(*self.ROOM_SECTION)
        if elements:
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});",
                elements[0],
            )
        else:
            self.driver.execute_script("window.scrollTo(0, Math.floor(document.body.scrollHeight * 0.35));")






