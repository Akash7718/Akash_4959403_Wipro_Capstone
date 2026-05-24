from selenium import webdriver

from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.firefox.service import Service as FirefoxService

from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from webdriver_manager.firefox import GeckoDriverManager

from utils.config_reader import ConfigReader


def _add_chromium_options(options):
    options.page_load_strategy = "eager"
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-http2")
    options.add_argument("--disable-quic")
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--no-sandbox")
    options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    if ConfigReader.get_headless():
        options.add_argument("--headless=new")

    return options


def _launch_chrome():
    print("\nLaunching Chrome Browser...\n")
    options = _add_chromium_options(webdriver.ChromeOptions())
    driver = webdriver.Chrome(
        service=ChromeService(ChromeDriverManager().install()),
        options=options
    )
    print("Chrome Browser Started Successfully")
    return driver


def _launch_edge():
    print("Launching Edge Browser...\n")
    edge_options = _add_chromium_options(webdriver.EdgeOptions())
    driver = webdriver.Edge(
        service=EdgeService(EdgeChromiumDriverManager().install()),
        options=edge_options
    )
    print("Edge Browser Started Successfully")
    return driver


def _launch_firefox():
    print("Launching Firefox Browser...\n")
    firefox_options = webdriver.FirefoxOptions()
    if ConfigReader.get_headless():
        firefox_options.add_argument("--headless")

    driver = webdriver.Firefox(
        service=FirefoxService(GeckoDriverManager().install()),
        options=firefox_options
    )
    try:
        driver.maximize_window()
    except Exception:
        pass
    print("Firefox Browser Started Successfully")
    return driver


def get_driver():
    launchers = {
        "chrome": _launch_chrome,
        "edge": _launch_edge,
        "firefox": _launch_firefox,
    }
    preferred_browser = ConfigReader.get_browser().lower()
    browser_order = [preferred_browser] + [
        browser for browser in ("chrome", "edge", "firefox")
        if browser != preferred_browser
    ]

    last_error = None
    for browser in browser_order:
        try:
            driver = launchers.get(browser, _launch_chrome)()
            driver.set_page_load_timeout(ConfigReader.get_timeout())
            driver.implicitly_wait(ConfigReader.get_implicit_wait())
            return driver
        except Exception as error:
            last_error = error
            print(f"\n{browser.title()} Failed: {error}\n")

    raise Exception(f"All Browsers Failed To Launch: {last_error}")
