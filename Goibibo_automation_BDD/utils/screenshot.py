import os
import re
from datetime import datetime


def capture_screenshot(driver, name="screenshot"):
    """Capture screenshot and return the file path."""
    screenshot_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'screenshots')
    os.makedirs(screenshot_dir, exist_ok=True)

    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    safe_name = re.sub(r'[<>:"/\\|?*]+', "_", name).strip("_") or "screenshot"
    file_path = os.path.join(screenshot_dir, f"{safe_name}_{timestamp}.png")
    try:
        driver.save_screenshot(file_path)
        return file_path
    except Exception:
        return None
