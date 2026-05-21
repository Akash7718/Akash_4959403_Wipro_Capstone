
import pytest

from pages.guest_details_page import GuestDetailsPage
from pages.home_page import HomePage
from pages.hotels_page import HotelsPage
from pages.login_page import LoginPage
from pages.payment_page import PaymentPage
from pages.room_selection_page import RoomSelectionPage
from utils.excel_reader import ExcelReader
from utils.logger import get_logger


@pytest.mark.usefixtures("driver")
class TestNegativeCases:
    def test_empty_guest_details_cannot_proceed(self, driver, test_data_path):
        logger = get_logger("test_negative")
        login_page = LoginPage(driver)
        home_page = HomePage(driver)
        hotels_page = HotelsPage(driver)
        rooms_page = RoomSelectionPage(driver)
        guest_page = GuestDetailsPage(driver)

        login_page.open_hotels_page()
        logger.info("Hotels page opened directly")
        login_page.close_initial_popup()
        logger.info("Initial popup closed")
        home_page.search_hotels_by_city("Kolkata")
        logger.info("Kolkata entered, first dropdown selected, and search submitted")
        hotels_page.close_hotel_popups()
        logger.info("Popup closed on hotels results page")
        hotels_page.click_first_hotel()
        logger.info("First hotel selected")
        rooms_page.switch_to_hotel_window()
        logger.info("Switched to hotel details window")
        rooms_page.close_popup()
        logger.info("Popup closed on hotel details page")
        rooms_page.select_first_room()
        logger.info("First available room selected")
        guest_page.click_proceed_to_payment()
        logger.info("Proceed to payment clicked without entering guest details")

        assert test_data_path.exists(), \
            "Test data Excel file was not found"
        assert guest_page.has_validation_error() is True, \
            "Validation error was not displayed for empty guest details"
        assert "payment" not in driver.current_url.lower(), \
            "User moved to payment page even though guest details were empty"
        logger.info("Empty guest details validation verified")

    def test_invalid_card_details_are_rejected(self, driver, test_data_path):
        logger = get_logger("test_negative")
        logger.info("Reading guest and invalid payment test data")
        excel = ExcelReader(test_data_path)
        guest = excel.get_first_row("GuestDetails")
        negative = excel.get_first_row("NegativeData")
        logger.info("Test data loaded")

        login_page = LoginPage(driver)
        home_page = HomePage(driver)
        hotels_page = HotelsPage(driver)
        rooms_page = RoomSelectionPage(driver)
        guest_page = GuestDetailsPage(driver)
        payment_page = PaymentPage(driver)

        login_page.open_hotels_page()
        logger.info("Hotels page opened directly")
        login_page.close_initial_popup()
        logger.info("Initial popup closed")
        home_page.search_hotels_by_city("Kolkata")
        logger.info("Kolkata entered, first dropdown selected, and search submitted")
        hotels_page.close_hotel_popups()
        logger.info("Popup closed on hotels results page")
        hotels_page.click_first_hotel()
        logger.info("First hotel selected")
        rooms_page.switch_to_hotel_window()
        logger.info("Switched to hotel details window")
        rooms_page.close_popup()
        logger.info("Popup closed on hotel details page")
        rooms_page.select_first_room()
        logger.info("First available room selected")
        guest_page.fill_guest_details(guest["first_name"], guest["last_name"], guest["email"], guest["mobile"])
        logger.info("Guest personal details entered")
        guest_page.fill_pincode_and_state(guest["pincode"], guest["state"])
        logger.info("Guest pincode and state entered")
        guest_page.check_billing_and_confirm()
        logger.info("Billing confirmation selected")
        guest_page.click_proceed_to_payment()
        logger.info("Proceeded to payment page")
        payment_page.select_card_payment()
        logger.info("Card payment option selected")
        payment_page.switch_to_payment_iframe()
        logger.info("Switched to payment iframe")
        payment_page.fill_card_details(
            negative["card_number"],
            negative["card_name"],
            negative["expiry_month"],
            negative["expiry_year"],
            negative["cvv"],
        )
        logger.info("Invalid payment card details entered")
        payment_page.click_pay()
        logger.info("Pay button clicked with invalid card details")

        assert payment_page.has_payment_error() is True, \
            "Payment error was not displayed for invalid card details"
        assert driver.current_url, \
            "Browser URL was empty after invalid payment attempt"
        logger.info("Invalid card payment rejection verified")

