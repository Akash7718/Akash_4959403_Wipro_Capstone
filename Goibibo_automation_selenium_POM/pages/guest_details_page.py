from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class GuestDetailsPage(BasePage):
    FIRST_NAME = (By.XPATH, "//input[contains(@placeholder,'First') or @name='firstName']")
    LAST_NAME = (By.XPATH, "//input[contains(@placeholder,'Last') or @name='lastName']")
    EMAIL = (By.XPATH, "//input[contains(@placeholder,'Email') or @type='email']")
    MOBILE = (By.XPATH, "//input[contains(@placeholder,'Mobile') or contains(@placeholder,'Phone') or @type='tel']")
    PINCODE = (By.XPATH, "//input[contains(@placeholder,'Pincode') or contains(@placeholder,'Pin code')]")
    STATE = (By.XPATH, "//input[contains(@placeholder,'State') or @name='state']")
    BILLING_CHECKBOX = (By.XPATH, "//input[@type='checkbox']/ancestor::*[self::label or self::span or self::div][1] | //input[@type='checkbox']")
    PROCEED_PAYMENT = (By.XPATH, "//button[contains(.,'Proceed') or contains(.,'Payment') or contains(.,'Pay')]")
    ERROR_MESSAGE = (By.XPATH, "//*[contains(@class,'error') or contains(@class,'Error') or contains(text(),'required') or contains(text(),'valid')]")

    def fill_guest_details(self, first_name: str, last_name: str, email: str, mobile: str) -> None:
        self.send_keys(self.FIRST_NAME, first_name)
        self.send_keys(self.LAST_NAME, last_name)
        self.send_keys(self.EMAIL, email)
        self.send_keys(self.MOBILE, mobile)

    def fill_pincode_and_state(self, pincode: str, state: str) -> None:
        self.send_keys(self.PINCODE, pincode)
        if self.is_visible(self.STATE, timeout=5):
            self.send_keys(self.STATE, state)

    def check_billing_and_confirm(self) -> None:
        if self.is_visible(self.BILLING_CHECKBOX, timeout=5):
            self.click(self.BILLING_CHECKBOX)

    def click_proceed_to_payment(self) -> None:
        self.click(self.PROCEED_PAYMENT)

    def has_validation_error(self) -> bool:
        return self.is_visible(self.ERROR_MESSAGE, timeout=8)

