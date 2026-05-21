from __future__ import annotations

from datetime import datetime
from pathlib import Path

from selenium.webdriver.remote.webdriver import WebDriver


def capture_screenshot(driver: WebDriver, test_name: str, status: str) -> Path:
    screenshots_dir = Path(__file__).resolve().parents[1] / "screenshots" / status
    screenshots_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    safe_name = "".join(char if char.isalnum() or char in ("_", "-") else "_" for char in test_name)
    path = screenshots_dir / f"{safe_name}_{timestamp}.png"
    driver.save_screenshot(str(path))
    return path

