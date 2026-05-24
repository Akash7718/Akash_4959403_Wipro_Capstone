from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
import time


class PaymentPage(BasePage):

    # Card payment option
    card_option_locators = [
        (By.XPATH, "//*[contains(text(),'Credit/Debit Card') or contains(text(),'Card')]"),
        (By.XPATH, "//*[contains(translate(normalize-space(.),'abcdefghijklmnopqrstuvwxyz','ABCDEFGHIJKLMNOPQRSTUVWXYZ'),'CARD')]"),
    ]

    # Card detail fields (often inside iframe)
    card_number_input_locators = [
        (By.XPATH, "//input[@name='cardNumber' or @placeholder='Card Number' or contains(@id,'card') or contains(@autocomplete,'cc-number')]"),
    ]
    card_name_input_locators = [
        (By.XPATH, "//input[@name='cardName' or @placeholder='Name on Card' or contains(@placeholder,'name') or contains(@autocomplete,'cc-name')]"),
    ]
    expiry_month_input_locators = [
        (By.XPATH, "//input[@name='expiryMonth' or @placeholder='MM' or contains(@autocomplete,'cc-exp-month')]"),
    ]
    expiry_year_input_locators = [
        (By.XPATH, "//input[@name='expiryYear' or @placeholder='YY' or @placeholder='YYYY' or contains(@autocomplete,'cc-exp-year')]"),
    ]
    cvv_input_locators = [
        (By.XPATH, "//input[@name='cvv' or @placeholder='CVV' or @type='password' or contains(@autocomplete,'cc-csc')]"),
    ]

    # Pay button
    pay_button = (By.XPATH, "//button[contains(text(),'Pay') or contains(text(),'PAY')]")

    # Payment iframe (if payment form is inside iframe)
    payment_iframe = (By.XPATH, "//iframe[contains(@src,'payment') or contains(@id,'payment') or contains(@class,'payment')]")

    def select_card_payment(self):
        """Click on Credit/Debit Card payment option."""
        self.click_first_available(self.card_option_locators, timeout=10)
        time.sleep(2)

    def switch_to_payment_iframe(self):
        """Switch to payment iframe if present."""
        try:
            iframe = self.wait.until(EC.presence_of_element_located(self.payment_iframe))
            self.driver.switch_to.frame(iframe)
            time.sleep(1)
        except:
            pass  # No iframe, fields are on main page

    def fill_card_details(self, card_number, card_name, expiry_month, expiry_year, cvv):
        """Fill in card payment details."""
        card_num = self.visible_first_available(self.card_number_input_locators)
        card_num.clear()
        card_num.send_keys(card_number)

        name_field = self.visible_first_available(self.card_name_input_locators)
        name_field.clear()
        name_field.send_keys(card_name)

        month_field = self.visible_first_available(self.expiry_month_input_locators)
        month_field.clear()
        month_field.send_keys(expiry_month)

        year_field = self.visible_first_available(self.expiry_year_input_locators)
        year_field.clear()
        year_field.send_keys(expiry_year)

        cvv_field = self.visible_first_available(self.cvv_input_locators)
        cvv_field.clear()
        cvv_field.send_keys(cvv)
        time.sleep(1)

    def click_pay(self):
        """Click the Pay button."""
        pay_btn = self.wait.until(EC.element_to_be_clickable(self.pay_button))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", pay_btn)
        pay_btn.click()
        time.sleep(3)

    def switch_back_from_iframe(self):
        """Switch back to default content from iframe."""
        self.driver.switch_to.default_content()
