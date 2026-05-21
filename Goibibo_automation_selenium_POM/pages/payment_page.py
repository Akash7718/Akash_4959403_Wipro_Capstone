from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class PaymentPage(BasePage):
    CARD_PAYMENT = (By.XPATH, "//*[contains(text(),'Credit') or contains(text(),'Debit') or contains(text(),'Card')]")
    PAYMENT_IFRAME = (By.XPATH, "//iframe[contains(@name,'payment') or contains(@src,'payment') or contains(@id,'payment') or contains(@src,'pay')]")
    CARD_NUMBER = (By.XPATH, "//input[contains(@placeholder,'Card Number') or contains(@name,'card') or contains(@id,'card')]")
    CARD_NAME = (By.XPATH, "//input[contains(@placeholder,'Name') or contains(@name,'name')]")
    EXPIRY_MONTH = (By.XPATH, "//input[contains(@placeholder,'MM') or contains(@name,'month')]")
    EXPIRY_YEAR = (By.XPATH, "//input[contains(@placeholder,'YY') or contains(@name,'year')]")
    CVV = (By.XPATH, "//input[contains(@placeholder,'CVV') or contains(@name,'cvv') or contains(@id,'cvv')]")
    PAY_BUTTON = (By.XPATH, "//button[contains(.,'Pay') or contains(.,'Make Payment')]")
    PAYMENT_ERROR = (By.XPATH, "//*[contains(@class,'error') or contains(@class,'Error') or contains(text(),'Invalid') or contains(text(),'valid')]")

    def select_card_payment(self) -> None:
        self.click(self.CARD_PAYMENT)

    def switch_to_payment_iframe(self) -> None:
        if self.is_visible(self.PAYMENT_IFRAME, timeout=10):
            iframe = self.wait_for_visible(self.PAYMENT_IFRAME)
            self.driver.switch_to.frame(iframe)
        WebDriverWait(self.driver, 5).until(lambda driver: driver.execute_script("return document.readyState") == "complete")

    def fill_card_details(
        self,
        card_number: str,
        card_name: str,
        expiry_month: str,
        expiry_year: str,
        cvv: str,
    ) -> None:
        self.send_keys(self.CARD_NUMBER, card_number)
        self.send_keys(self.CARD_NAME, card_name)
        self.send_keys(self.EXPIRY_MONTH, expiry_month)
        self.send_keys(self.EXPIRY_YEAR, expiry_year)
        self.send_keys(self.CVV, cvv)

    def click_pay(self) -> None:
        self.click(self.PAY_BUTTON)

    def switch_back_from_iframe(self) -> None:
        self.driver.switch_to.default_content()

    def has_payment_error(self) -> bool:
        return self.is_visible(self.PAYMENT_ERROR, timeout=8)

