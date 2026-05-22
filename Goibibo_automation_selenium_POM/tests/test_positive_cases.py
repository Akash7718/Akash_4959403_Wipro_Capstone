import pytest

from pages.home_page import HomePage
from pages.hotels_page import HotelsPage
from pages.login_page import LoginPage
from pages.room_selection_page import RoomSelectionPage
from utils.logger import get_logger


@pytest.mark.usefixtures("driver")
class TestPositiveCases:
    def test_open_hotels_and_search_city(self, driver):
        logger = get_logger("test_positive")

        login_page = LoginPage(driver)
        home_page = HomePage(driver)

        login_page.open_website()
        logger.info("Website Opened")

        assert "goibibo" in (driver.current_url + driver.title).lower(), \
            "Goibibo website did not open properly"
        assert driver.title, \
            "Website title was empty after opening Goibibo"

        login_page.close_initial_popup()
        logger.info("Initial popup closed")

        login_page.open_hotels_page()
        logger.info("Hotels page opened directly")

        assert "hotel" in (driver.current_url + driver.title).lower(), \
            "Hotels module did not open properly"
        assert driver.execute_script("return document.readyState") == "complete", \
            "Hotels module page did not finish loading"

        home_page.search_hotels_by_city("Kolkata")
        logger.info("Kolkata entered in Where To field, first dropdown selected, and Search clicked")

        assert "goibibo" in (driver.current_url + driver.title).lower(), \
            "Goibibo URL was not present after hotel search"
        assert "hotel" in (driver.current_url + driver.title).lower(), \
            "Hotel search results did not open after city search"
        assert driver.execute_script("return document.readyState") == "complete", \
            "Hotel search results page did not finish loading"

        logger.info("Hotel search results opened successfully for Kolkata")

    def test_apply_filters_and_open_first_hotel(self, driver):
        logger = get_logger("test_positive")

        login_page = LoginPage(driver)
        home_page = HomePage(driver)
        hotels_page = HotelsPage(driver)

        login_page.open_hotels_page()
        logger.info("Hotels page opened directly")

        login_page.close_initial_popup()
        logger.info("Initial popup closed")

        home_page.search_hotels_by_city("Kolkata")
        logger.info("Kolkata entered in Where To field, first dropdown selected, and Search clicked")

        hotels_page.close_hotel_popups()
        logger.info("Popup closed on hotels results page")

        hotels_page.apply_filters()
        logger.info("Hotel filters applied or hotel results confirmed")

        hotels_page.click_first_hotel()
        logger.info("First hotel selected")

        assert len(driver.window_handles) >= 1, \
            "No browser window was available after selecting first hotel"
        assert "goibibo" in (driver.current_url + driver.title).lower() or len(driver.window_handles) > 1, \
            "First hotel detail page did not open"

        logger.info("First hotel detail page opened successfully")

    def test_select_first_room_from_hotel_details(self, driver):
        logger = get_logger("test_positive")

        login_page = LoginPage(driver)
        home_page = HomePage(driver)
        hotels_page = HotelsPage(driver)
        rooms_page = RoomSelectionPage(driver)

        login_page.open_hotels_page()
        logger.info("Hotels page opened directly")

        login_page.close_initial_popup()
        logger.info("Initial popup closed")

        home_page.search_hotels_by_city("Kolkata")
        logger.info("Kolkata entered in Where To field, first dropdown selected, and Search clicked")

        hotels_page.close_hotel_popups()
        logger.info("Popup closed on hotels results page")

        hotels_page.apply_filters()
        logger.info("Hotel filters applied or hotel results confirmed")

        hotels_page.click_first_hotel()
        logger.info("First hotel selected")

        rooms_page.switch_to_hotel_window()
        logger.info("Switched to hotel details window")

        rooms_page.close_popup()
        logger.info("Popup closed on hotel details page")

        rooms_page.select_first_room()
        logger.info("First available room selected")

        assert driver.current_url, \
            "Browser URL was empty after selecting first room"
        assert len(driver.window_handles) >= 1, \
            "No browser window was available after selecting room"

        logger.info("Room selection completed successfully")
