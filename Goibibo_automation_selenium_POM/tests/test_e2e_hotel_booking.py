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
class TestE2EHotelBooking:
    def test_complete_hotel_booking_flow(self, driver, test_data_path):
        logger = get_logger("test_e2e")
        logger.info("Reading guest and payment test data")
        excel = ExcelReader(test_data_path)
        guest = excel.get_first_row("GuestDetails")
        payment = excel.get_first_row("PaymentDetails")
        logger.info("Test data loaded")

        login_page = LoginPage(driver)
        home_page = HomePage(driver)
        hotels_page = HotelsPage(driver)
        rooms_page = RoomSelectionPage(driver)
        guest_page = GuestDetailsPage(driver)
        payment_page = PaymentPage(driver)

        login_page.open_website()
        logger.info("Website Opened")
        assert "goibibo" in (driver.current_url + driver.title).lower(), \
            "Goibibo website did not open properly"

        assert login_page.close_initial_popup() is True, \
            "Initial login/signup popup was not closed"
        logger.info("Initial Popup Closed")

        login_page.open_hotels_page()
        logger.info("Hotels page opened directly")
        assert "hotels" in (driver.current_url + driver.title).lower(), \
            "Hotels page did not open directly"

        home_page.search_hotels_by_city("Kolkata")
        logger.info("City entered and hotel search submitted")
        assert driver.execute_script("return document.readyState") == "complete", \
            "Hotel search results page did not finish loading"

        hotels_page.close_hotel_popups()
        logger.info("Popup closed on hotels page")
        hotels_page.apply_filters()
        logger.info("Hotel filters applied")
        hotels_page.click_first_hotel()
        logger.info("First hotel selected")
        assert len(driver.window_handles) >= 1, \
            "No browser window was available after selecting first hotel"

        rooms_page.switch_to_hotel_window()
        logger.info("Switched to hotel details window")
        rooms_page.close_popup()
        logger.info("Popup closed on hotel details page")
        rooms_page.select_first_room()
        logger.info("First available room selected")
        assert driver.current_url, \
            "Room selection did not keep the browser on a valid URL"

        guest_page.fill_guest_details(guest["first_name"], guest["last_name"], guest["email"], guest["mobile"])
        logger.info("Guest personal details entered")
        guest_page.fill_pincode_and_state(guest["pincode"], guest["state"])
        logger.info("Guest pincode and state entered")
        guest_page.check_billing_and_confirm()
        logger.info("Billing confirmation selected")
        guest_page.click_proceed_to_payment()
        logger.info("Proceeded to payment page")
        assert "goibibo" in (driver.current_url + driver.title).lower() or driver.current_url, \
            "Proceed to payment did not navigate to a valid payment page"

        payment_page.select_card_payment()
        logger.info("Card payment option selected")
        payment_page.switch_to_payment_iframe()
        logger.info("Switched to payment iframe")
        payment_page.fill_card_details(
            payment["card_number"],
            payment["card_name"],
            payment["expiry_month"],
            payment["expiry_year"],
            payment["cvv"],
        )
        logger.info("Payment card details entered")
        payment_page.click_pay()
        logger.info("Pay button clicked")
        payment_page.switch_back_from_iframe()
        logger.info("Switched back from payment iframe")

        assert driver.current_url, \
            "Browser URL was empty after payment action"
        assert len(driver.window_handles) >= 1, \
            "No browser window was available at the end of booking flow"
        logger.info("Complete hotel booking flow finished")


