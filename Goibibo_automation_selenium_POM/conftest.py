from __future__ import annotations

from pathlib import Path

import allure
import pytest

from utils.driver import get_driver
from utils.logger import get_logger
from utils.screenshot import capture_screenshot


PROJECT_ROOT = Path(__file__).resolve().parent


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser: chrome or firefox")
    parser.addoption("--headless", action="store_true", help="Run browser in headless mode")


@pytest.fixture
def test_data_path() -> Path:
    return PROJECT_ROOT / "test_data" / "test_data.xlsx"


@pytest.fixture
def driver(request):
    logger = get_logger("conftest")
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    logger.info("Launching browser...")
    logger.info("Browser selected: %s, headless=%s", browser, headless)
    driver_instance = get_driver(browser=browser, headless=headless)
    request.node.driver = driver_instance

    yield driver_instance

    logger.info("Browser closed.")
    driver_instance.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call":
        return

    driver_instance = getattr(item, "driver", None)
    if driver_instance is None:
        return

    status = "passed" if report.passed else "failed" if report.failed else "skipped"
    screenshot_path = capture_screenshot(driver_instance, item.name, status)

    logger = get_logger("conftest")
    if report.failed:
        logger.error("Test FAILED: %s - Screenshot: %s", item.name, screenshot_path)
    elif report.passed:
        logger.info("Test PASSED: %s - Screenshot: %s", item.name, screenshot_path)
    else:
        logger.info("Test SKIPPED: %s - Screenshot: %s", item.name, screenshot_path)

    try:
        allure.attach.file(
            str(screenshot_path),
            name=f"{item.name}_{status}",
            attachment_type=allure.attachment_type.PNG,
        )
    except Exception:
        get_logger(item.name).exception("Unable to attach screenshot to Allure")