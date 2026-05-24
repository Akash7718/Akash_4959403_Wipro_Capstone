from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
import time


class GuestDetailsPage(BasePage):

    # Guest detail fields
    first_name_input_locators = [
        (By.XPATH, "//input[@placeholder='First Name' or @name='firstName' or contains(@id,'first')]"),
        (By.XPATH, "(//input[contains(@placeholder,'Name') or contains(@name,'name')])[1]"),
    ]
    last_name_input_locators = [
        (By.XPATH, "//input[@placeholder='Last Name' or @name='lastName' or contains(@id,'last')]"),
        (By.XPATH, "(//input[contains(@placeholder,'Name') or contains(@name,'name')])[2]"),
    ]
    email_input_locators = [
        (By.XPATH, "//input[@placeholder='Email' or @type='email' or contains(@name,'email')]"),
    ]
    mobile_input_locators = [
        (By.XPATH, "//input[@placeholder='Mobile No' or @placeholder='Mobile Number' or contains(@name,'mobile') or contains(@name,'phone')]"),
        (By.XPATH, "//input[@type='tel']"),
    ]

    # Pincode and State
    pincode_input_locators = [
        (By.XPATH, "//input[@placeholder='Pincode' or @name='pincode' or contains(@placeholder,'Pin')]"),
    ]
    state_input_locators = [
        (By.XPATH, "//input[@placeholder='State' or @name='state']"),
    ]

    # Billing checkbox and confirm button
    billing_checkbox = (By.XPATH, "//input[@type='checkbox']//ancestor::label | //span[contains(text(),'billing')]//ancestor::label | //input[contains(@id,'billing') or contains(@name,'billing')]")
    confirm_button = (By.XPATH, "//button[contains(text(),'Confirm') or contains(text(),'CONFIRM')]")

    # Proceed to payment
    proceed_button = (By.XPATH, "//button[contains(text(),'Proceed') or contains(text(),'PROCEED') or contains(text(),'PAY NOW') or contains(text(),'Pay Now')]")

    def fill_guest_details(self, first_name, last_name, email, mobile):
        """Fill in guest first name, last name, email and mobile."""
        fname = self.visible_first_available(self.first_name_input_locators)
        fname.clear()
        fname.send_keys(first_name)

        lname = self.visible_first_available(self.last_name_input_locators)
        lname.clear()
        lname.send_keys(last_name)

        email_field = self.visible_first_available(self.email_input_locators)
        email_field.clear()
        email_field.send_keys(email)

        mobile_field = self.visible_first_available(self.mobile_input_locators)
        mobile_field.clear()
        mobile_field.send_keys(mobile)
        time.sleep(1)

    def fill_pincode_and_state(self, pincode, state):
        """Fill pincode and state fields."""
        pin = self.visible_first_available(self.pincode_input_locators)
        pin.clear()
        pin.send_keys(pincode)
        time.sleep(2)

        # State may auto-fill from pincode, if not fill manually
        try:
            state_field = self.visible_first_available(self.state_input_locators, timeout=4)
            if not state_field.get_attribute('value'):
                state_field.clear()
                state_field.send_keys(state)
        except:
            pass
        time.sleep(1)

    def check_billing_and_confirm(self):
        """Check the save billing details checkbox and click confirm."""
        try:
            checkbox = self.wait.until(EC.element_to_be_clickable(self.billing_checkbox))
            if not checkbox.is_selected():
                checkbox.click()
        except:
            pass
        time.sleep(1)

        try:
            confirm_btn = self.wait.until(EC.element_to_be_clickable(self.confirm_button))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", confirm_btn)
            confirm_btn.click()
        except:
            pass
        time.sleep(2)

    def click_proceed_to_payment(self):
        """Click proceed to payment button."""
        proceed_btn = self.wait.until(EC.element_to_be_clickable(self.proceed_button))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", proceed_btn)
        proceed_btn.click()
        time.sleep(3)
