import configparser
from pathlib import Path


class ConfigReader:
    CONFIG_PATH = Path(__file__).resolve().parents[1] / "config" / "config.ini"

    @classmethod
    def _config(cls):
        config = configparser.ConfigParser()
        config.read(cls.CONFIG_PATH)
        return config["DEFAULT"]

    @classmethod
    def get_base_url(cls):
        return cls._config().get("base_url", "https://www.goibibo.com/hotels/")

    @classmethod
    def get_browser(cls):
        return cls._config().get("browser", "chrome")

    @classmethod
    def get_timeout(cls):
        return cls._config().getint("timeout", 20)

    @classmethod
    def get_implicit_wait(cls):
        return cls._config().getint("implicit_wait", 5)

    @classmethod
    def get_headless(cls):
        return cls._config().getboolean("headless", False)

    @classmethod
    def use_mock_on_site_error(cls):
        return cls._config().getboolean("use_mock_on_site_error", True)

    @classmethod
    def use_direct_url_fallback(cls):
        return cls._config().getboolean("use_direct_url_fallback", True)

    @classmethod
    def get_direct_search_url(cls):
        return cls._config().get("direct_search_url", "https://www.goibibo.com/hotels/hotels-in-delhi-ct/")

    @classmethod
    def get_direct_hotel_url(cls):
        return cls._config().get("direct_hotel_url", "").strip()
