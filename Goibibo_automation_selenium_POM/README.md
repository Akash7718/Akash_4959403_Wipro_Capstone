# Goibibo Hotel Booking Automation

Selenium Python automation framework for Goibibo hotel booking with Pytest, Page Object Model, Allure reports, Excel-driven test data, logging, screenshots, and positive, negative, and E2E tests.

## Features

- Python + Selenium WebDriver
- Pytest test runner
- Page Object Model
- Explicit waits
- Allure results
- Excel data reading with OpenPyXL
- Logging to `logs/automation.log`
- Screenshots saved for both passed and failed tests
- Positive, negative, and end-to-end hotel booking flows

## Project Structure

```text
Goibibo_automation/
├── pages/
├── tests/
├── utils/
├── test_data/
├── logs/
├── screenshots/
├── allure-results/
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Setup

```bash
cd Goibibo_automation
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Install Allure command line separately if you want to generate HTML reports:

```bash
allure serve allure-results
```

## Run Tests

```bash
pytest
```

Headless run:

```bash
pytest --headless
```

Firefox:

```bash
pytest --browser firefox
```

## Notes

Goibibo is a live consumer website, so locators and popups can change without notice. The framework uses resilient XPath/CSS locators, explicit waits, fallback popup handling, 60-second page load timeout, and screenshots for every test outcome to make failures easier to debug.

The tests intentionally do not use `allure.step`. Allure result generation is configured through `pytest.ini`, and screenshots are attached from the Pytest hook.
