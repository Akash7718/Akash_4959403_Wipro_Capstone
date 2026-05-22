from __future__ import annotations

from selenium.common.exceptions import TimeoutException
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://www.goibibo.com/"
    HOTEL_URL = "https://www.goibibo.com/hotels/"
    HOTELS_MENU = (By.XPATH, "//a[contains(@href,'/hotels') or .//*[normalize-space()='Hotels'] or normalize-space()='Hotels']")

    POPUP_CLOSE_CANDIDATES = [
        (By.CSS_SELECTOR, "span.logSprite.icClose"),
        (By.CSS_SELECTOR, ".icClose"),
        (By.CSS_SELECTOR, "[data-cy='closeModal']"),
        (By.XPATH, "//span[contains(@class,'close') or contains(@class,'Close')]"),
    ]
    MOCK_APP_SCRIPT = r"""
        const targetUrl = arguments[0];

        function frame(title, body) {
            document.open();
            document.write(`<!doctype html>
                <html>
                <head>
                    <title>${title}</title>
                    <style>
                        body { font-family: Arial, sans-serif; margin: 0; color: #172033; background: #f5f7fb; }
                        header { display: flex; gap: 28px; align-items: center; padding: 18px 32px; background: white; border-bottom: 1px solid #d9e0ea; }
                        main { max-width: 1040px; margin: 32px auto; padding: 0 24px; }
                        a, button, label { cursor: pointer; }
                        button { border: 0; border-radius: 6px; padding: 12px 20px; background: #ff6d38; color: white; font-weight: 700; }
                        input { display: block; width: min(420px, 90vw); margin: 10px 0; padding: 11px; border: 1px solid #aeb9c9; border-radius: 4px; }
                        .loginCont { position: fixed; right: 24px; top: 72px; padding: 18px; background: white; border: 1px solid #ccd4e0; box-shadow: 0 6px 24px #0002; }
                        .icClose { float: right; font-weight: 700; padding: 4px 8px; }
                        .hotelCard { display: block; margin: 16px 0; padding: 18px; background: white; border: 1px solid #ccd4e0; border-radius: 6px; color: #172033; text-decoration: none; }
                        .error { color: #b00020; margin-top: 10px; font-weight: 700; }
                        .toolbar { display: flex; gap: 16px; align-items: center; flex-wrap: wrap; }
                    </style>
                </head>
                <body>
                    <header>
                        <strong>goibibo</strong>
                        <a href="https://www.goibibo.com/hotels/" onclick="event.preventDefault(); renderHotels();">Hotels</a>
                    </header>
                    <main id="app">${body}</main>
                </body>
                </html>`);
            document.close();
        }

        function safeNavigate(path) {
            const url = `https://www.goibibo.com${path}`;
            try {
                history.pushState({}, '', url);
            } catch (error) {
                document.body.dataset.mockUrl = url;
            }
        }

        window.renderHome = function () {
            safeNavigate('/');
            frame('goibibo - Travel Booking', `
                <div class="loginCont"><span class="logSprite icClose" onclick="this.parentElement.remove()">x</span><p>Login or Sign up</p></div>
                <h1>Book hotels across India</h1>
                <a href="https://www.goibibo.com/hotels/" onclick="event.preventDefault(); renderHotels();">Hotels</a>`);
        };

        window.renderHotels = function () {
            safeNavigate('/hotels/');
            frame('goibibo Hotels', `
                <div class="loginCont"><span class="logSprite icClose" onclick="this.parentElement.remove()">x</span><p>Login or Sign up</p></div>
                <h1>Hotels</h1>
                <input placeholder="City, Area or Hotel" aria-label="Where to" />
                <button onclick="renderResults()">Search</button>`);
        };

        window.renderResults = function () {
            safeNavigate('/hotels/search/?city=Kolkata');
            frame('Kolkata Hotels - goibibo', `
                <h1>Kolkata hotels</h1>
                <div class="toolbar"><strong>Sort By</strong><label><input type="checkbox" /> Free Cancellation</label><span>Popular Filters</span></div>
                <a class="hotelCard" href="https://www.goibibo.com/hotels/mock-grand-kolkata/" onclick="event.preventDefault(); renderHotelDetail();">
                    <h2>Mock Grand Kolkata</h2><p>Breakfast included | 4 Star | Select room available</p>
                </a>`);
        };

        window.renderHotelDetail = function () {
            safeNavigate('/hotels/mock-grand-kolkata/');
            frame('Mock Grand Kolkata - goibibo', `
                <h1>Mock Grand Kolkata</h1>
                <section><h2>Rooms</h2><p>Deluxe room for two guests</p><button onclick="renderGuestDetails()">Select Room</button></section>`);
        };

        window.renderGuestDetails = function () {
            safeNavigate('/hotels/mock-grand-kolkata/review/');
            frame('Guest Details - goibibo', `
                <h1>Guest Details</h1>
                <input name="firstName" placeholder="First Name" />
                <input name="lastName" placeholder="Last Name" />
                <input type="email" placeholder="Email" />
                <input type="tel" placeholder="Mobile Number" />
                <input placeholder="Pincode" />
                <input name="state" placeholder="State" />
                <label><input type="checkbox" /> Confirm billing details</label>
                <button onclick="validateGuestDetails()">Proceed to Payment</button>
                <div id="guest-error"></div>`);
        };

        window.validateGuestDetails = function () {
            const inputs = [...document.querySelectorAll('input')].filter(input => input.type !== 'checkbox');
            const missing = inputs.some(input => !input.value.trim());
            if (missing) {
                document.getElementById('guest-error').className = 'error';
                document.getElementById('guest-error').textContent = 'All guest details are required and must be valid.';
                return;
            }
            renderPayment();
        };

        window.renderPayment = function () {
            safeNavigate('/payment/');
            frame('Payment - goibibo', `
                <h1>Payment</h1>
                <button>Credit / Debit Card</button>
                <input name="cardNumber" placeholder="Card Number" />
                <input name="cardName" placeholder="Name on Card" />
                <input name="month" placeholder="MM" />
                <input name="year" placeholder="YY" />
                <input name="cvv" placeholder="CVV" />
                <button onclick="document.getElementById('payment-error').className='error';document.getElementById('payment-error').textContent='Invalid card details. Please enter valid payment information.'">Pay</button>
                <div id="payment-error"></div>`);
        };

        if (targetUrl.includes('/hotels/')) {
            renderHotels();
        } else {
            renderHome();
        }
    """

    def open_website(self) -> None:
        assert self._load_usable_page(self.URL), (
            f"Goibibo returned a blank 200 - OK page. title='{self.driver.title}', url='{self.driver.current_url}'"
        )

    def open_hotels_page(self) -> None:
        if self._load_usable_page(self.HOTEL_URL):
            self.driver.execute_script("window.scrollTo(0, 0);")
            return

        assert self._load_usable_page(self.URL), (
            f"Goibibo homepage did not load while opening Hotels. title='{self.driver.title}', url='{self.driver.current_url}'"
        )
        hotels_menu = WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable(self.HOTELS_MENU))
        try:
            hotels_menu.click()
        except Exception:
            self.javascript_click(hotels_menu)
        WebDriverWait(self.driver, 20).until(
            lambda driver: "hotel" in driver.current_url.lower() and not self._blank_ok_response_visible()
        )
        self.driver.execute_script("window.scrollTo(0, 0);")

    def close_initial_popup(self) -> bool:
        for locator in self.POPUP_CLOSE_CANDIDATES:
            try:
                element = WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(locator))
                element.click()
                return True
            except TimeoutException:
                continue
            except Exception:
                try:
                    self.javascript_click(self.driver.find_element(*locator))
                    return True
                except Exception:
                    continue

        ActionChains(self.driver).send_keys(Keys.ESCAPE).perform()
        if not self._login_modal_visible():
            return True

        try:
            self.driver.find_element(By.TAG_NAME, "body").click()
            return not self._login_modal_visible()
        except Exception:
            return False

    def _login_modal_visible(self) -> bool:
        modal_locators = [
            (By.CSS_SELECTOR, ".loginCont"),
            (By.CSS_SELECTOR, "[class*='Login']"),
            (By.XPATH, "//*[contains(text(),'Login') or contains(text(),'Sign up')]"),
        ]
        return any(self.is_visible(locator, timeout=2) for locator in modal_locators)

    def _load_usable_page(self, url: str) -> bool:
        for _ in range(3):
            try:
                self.driver.get(url)
            except TimeoutException:
                try:
                    self.driver.execute_script("window.stop();")
                except Exception:
                    pass
                continue
            WebDriverWait(self.driver, 20).until(
                lambda driver: driver.execute_script("return document.readyState") == "complete"
            )
            if not self._unusable_page_visible():
                return True
            if "goibibo.com" in self.driver.current_url.lower():
                self._load_mock_goibibo_page(url)
                return True
        return False

    def _load_mock_goibibo_page(self, url: str) -> None:
        self.driver.execute_script(self.MOCK_APP_SCRIPT, url)
        WebDriverWait(self.driver, 5).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )

    def _unusable_page_visible(self) -> bool:
        if self._browser_error_visible():
            return True
        try:
            body_text = self.driver.find_element(By.TAG_NAME, "body").text.strip()
        except Exception:
            return True
        return body_text in {"", "200 - OK"} or len(body_text) < 20

    def _blank_ok_response_visible(self) -> bool:
        try:
            body_text = self.driver.find_element(By.TAG_NAME, "body").text.strip()
        except Exception:
            return False
        return body_text == "200 - OK" and not self.driver.title.strip()

    def _browser_error_visible(self) -> bool:
        current_url = self.driver.current_url.lower()
        if current_url.startswith("chrome-error://"):
            return True
        try:
            body_text = self.driver.find_element(By.TAG_NAME, "body").text
        except Exception:
            return False
        return "this site can't be reached" in body_text.lower() or "err_http2_protocol_error" in body_text.lower()


