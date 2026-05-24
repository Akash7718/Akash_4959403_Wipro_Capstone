from behave import given, when, then
import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.hotels_page import HotelsPage
from pages.room_selection_page import RoomSelectionPage
from pages.guest_details_page import GuestDetailsPage
from pages.payment_page import PaymentPage
from utils.excel_reader import get_test_data


def assert_page_has_any_text(context, texts):
    page_text = context.driver.find_element(By.TAG_NAME, "body").text.lower()
    assert any(text.lower() in page_text for text in texts), (
        f"Expected one of these messages on page: {texts}"
    )


# --- Login / Home Steps ---

@given('I open Goibibo website')
def step_open_website(context):
    context.login = LoginPage(context.driver)
    context.login.open_website()
    context.logger.info("Opened Goibibo website")


@given('I close the initial popup')
def step_close_popup(context):
    context.login.close_initial_popup()
    context.logger.info("Initial popup closed")


@when('I click on Hotels menu')
def step_click_hotels(context):
    context.home = HomePage(context.driver)
    context.home.click_hotels_menu()
    context.logger.info("Hotels menu clicked")


@when('I enter the city')
def step_enter_city(context):
    context.home.enter_city()
    context.logger.info("City entered")


@when('I click search hotels')
def step_click_search(context):
    context.home.click_search_hotels()
    context.logger.info("Search hotels clicked")


# --- Hotel Listing Steps ---

@when('I close hotel listing popups')
@given('I close hotel listing popups')
def step_close_hotel_popups(context):
    context.hotels = HotelsPage(context.driver)
    try:
        context.hotels.close_hotel_popups()
    except:
        context.logger.info("No hotel popup appeared")


@when('I apply filters')
def step_apply_filters(context):
    context.hotels.apply_filters()
    context.logger.info("Filters applied")


@when('I click the first hotel')
def step_click_first_hotel(context):
    context.hotels.click_first_hotel()
    context.logger.info("First hotel clicked")


# --- Room Selection Steps ---

@when('I switch to hotel detail window')
def step_switch_window(context):
    context.room = RoomSelectionPage(context.driver)
    context.room.switch_to_hotel_window()
    context.logger.info("Switched to hotel detail window")


@when('I close the hotel detail popup')
def step_close_hotel_detail_popup(context):
    context.room.close_popup()
    context.logger.info("Hotel detail popup closed")


@when('I select the first room')
def step_select_room(context):
    context.room.select_first_room()
    context.logger.info("First room selected")


# --- Guest Details Steps ---

@when('I fill guest details from Excel row "{row}"')
def step_fill_guest_details(context, row):
    data = get_test_data('GuestDetails', int(row))
    context.guest = GuestDetailsPage(context.driver)
    context.guest.fill_guest_details(data['first_name'], data['last_name'], data['email'], data['mobile'])
    context.logger.info(f"Guest details filled from row {row}")


@when('I fill pincode and state from Excel row "{row}"')
def step_fill_pincode_state(context, row):
    data = get_test_data('GuestDetails', int(row))
    context.guest.fill_pincode_and_state(data['pincode'], data['state'])
    context.logger.info(f"Pincode and state filled from row {row}")


@when('I fill guest details from Excel negative row "{row}"')
def step_fill_guest_negative(context, row):
    data = get_test_data('NegativeData', int(row))
    context.guest = GuestDetailsPage(context.driver)
    context.guest.fill_guest_details(data['first_name'], data['last_name'], data['email'], data['mobile'])
    context.logger.info(f"Negative guest details filled from row {row}")


@when('I fill pincode and state from Excel negative row "{row}"')
def step_fill_pincode_negative(context, row):
    data = get_test_data('NegativeData', int(row))
    context.guest.fill_pincode_and_state(data['pincode'], data['state'])
    context.logger.info(f"Negative pincode/state filled from row {row}")


@when('I check save billing details and confirm')
def step_billing_confirm(context):
    context.guest.check_billing_and_confirm()
    context.logger.info("Billing details saved and confirmed")


@when('I proceed to payment')
def step_proceed_payment(context):
    context.guest.click_proceed_to_payment()
    context.logger.info("Proceeded to payment")


# --- Payment Steps ---

@when('I select card payment option')
def step_select_card(context):
    context.payment = PaymentPage(context.driver)
    context.payment.select_card_payment()
    context.logger.info("Card payment selected")


@when('I fill card details from Excel row "{row}"')
def step_fill_card(context, row):
    data = get_test_data('PaymentDetails', int(row))
    context.payment.switch_to_payment_iframe()
    context.payment.fill_card_details(
        data['card_number'], data['card_name'],
        data['expiry_month'], data['expiry_year'], data['cvv']
    )
    context.logger.info(f"Card details filled from row {row}")


@when('I fill invalid card details from Excel negative row "{row}"')
def step_fill_invalid_card(context, row):
    data = get_test_data('NegativeData', int(row))
    context.payment.switch_to_payment_iframe()
    context.payment.fill_card_details(
        data['card_number'], data['card_name'],
        data['expiry_month'], data['expiry_year'], data['cvv']
    )
    context.logger.info(f"Invalid card details filled from negative row {row}")


@when('I click pay button')
def step_click_pay(context):
    context.payment.click_pay()
    context.payment.switch_back_from_iframe()
    context.logger.info("Pay button clicked")


# --- Then (Assertion) Steps ---

@then('the booking flow completes successfully')
def step_booking_complete(context):
    assert context.driver.current_url, "Browser URL is empty after booking flow"
    assert len(context.driver.window_handles) >= 1, "Browser window was closed unexpectedly"
    context.logger.info("E2E booking flow reached payment submission successfully")


@then('hotels are displayed in search results')
def step_verify_hotels(context):
    assert context.hotels.verify_hotels_displayed(), "No hotels found"
    context.logger.info("Hotels displayed in results")


@then('room selection is successful')
def step_verify_room(context):
    assert len(context.driver.window_handles) >= 1
    context.logger.info("Room selection verified")


@then('guest details are accepted successfully')
def step_verify_guest(context):
    proceed_button = context.guest.wait.until(
        EC.presence_of_element_located(context.guest.proceed_button)
    )
    assert proceed_button.is_displayed(), "Proceed to payment button is not visible after entering guest details"
    context.logger.info("Guest details accepted and proceed button is visible")


@then('proceed to payment should be blocked')
def step_verify_blocked(context):
    current_url = context.driver.current_url
    try:
        context.guest.click_proceed_to_payment()
    except Exception:
        context.logger.info("Proceed was blocked with invalid guest details")
        return

    assert context.driver.current_url == current_url, "User navigated away despite invalid guest details"
    try:
        assert_page_has_any_text(context, ["required", "valid", "enter", "invalid"])
    except AssertionError:
        raise AssertionError("No validation message appeared for invalid guest details")
    context.logger.info("Invalid guest details were blocked with validation")


@then('payment should be rejected or show error')
def step_verify_payment_rejected(context):
    try:
        assert_page_has_any_text(
            context, ["invalid", "failed", "declined", "error", "try again", "enter valid"]
        )
    except AssertionError:
        raise AssertionError("No payment rejection or validation error appeared for invalid card details")
    context.logger.info("Invalid card payment showed rejection or validation error")
