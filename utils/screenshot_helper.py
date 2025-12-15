import os
from datetime import datetime

OUTPUT_DIR = os.path.join(os.getcwd(), 'reports', 'screenshots')
os.makedirs(OUTPUT_DIR, exist_ok=True)

class ScreenshotHelper:
    @staticmethod
    def capture_on_failure(driver, test_name: str):
        now = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{test_name}_{now}.png"
        path = os.path.join(OUTPUT_DIR, filename)
        driver.save_screenshot(path)
        return path
