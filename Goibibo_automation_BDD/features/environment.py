import allure
import os
from utils.driver import get_driver
from utils.logger import get_logger
from utils.screenshot import capture_screenshot
from utils.config_reader import ConfigReader

ALLURE_RESULTS_DIR = "allure-results"
logger = get_logger("behave")

def before_all(context):
    context.logger = logger
    os.makedirs(ALLURE_RESULTS_DIR, exist_ok=True)
    with open(os.path.join(ALLURE_RESULTS_DIR, "environment.properties"), "w", encoding="utf-8") as env_file:
        env_file.write("Project=Goibibo Automation BDD\n")
        env_file.write("Framework=Behave + Selenium\n")
        env_file.write(f"Browser={ConfigReader.get_browser()}\n")
        env_file.write(f"BaseUrl={ConfigReader.get_base_url()}\n")
        env_file.write(f"Headless={ConfigReader.get_headless()}\n")
        env_file.write("Application=Goibibo Hotels\n")
    context.logger.info("Test suite started")


def before_scenario(context, scenario):
    context.logger.info(f"Starting scenario: {scenario.name}")
    allure.dynamic.feature(scenario.feature.name)
    allure.dynamic.story(scenario.name)
    context.driver = get_driver()


def after_step(context, step):
    if hasattr(context, 'driver') and context.driver:
        if step.status == "failed":
            screenshot_path = capture_screenshot(context.driver, step.name.replace(" ", "_"))
            context.logger.error(f"Step FAILED: {step.name} - Screenshot: {screenshot_path}")
            if screenshot_path:
                allure.attach.file(screenshot_path, name="failure_screenshot", attachment_type=allure.attachment_type.PNG)


def after_scenario(context, scenario):
    if hasattr(context, 'driver') and context.driver:
        if scenario.status == "failed":
            screenshot_path = capture_screenshot(context.driver, scenario.name.replace(" ", "_"))
            if screenshot_path:
                allure.attach.file(screenshot_path, name="scenario_failure", attachment_type=allure.attachment_type.PNG)
        else:
            screenshot_path = capture_screenshot(context.driver, scenario.name.replace(" ", "_"))
            if screenshot_path:
                allure.attach.file(screenshot_path, name="scenario_passed", attachment_type=allure.attachment_type.PNG)
        try:
            context.driver.quit()
        except Exception:
            pass
        context.logger.info(f"Scenario finished: {scenario.name} - Status: {scenario.status}")


def after_all(context):
    context.logger.info("Test suite completed")
