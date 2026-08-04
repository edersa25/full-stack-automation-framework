from datetime import datetime


def save_screenshot(driver, name):

    filename = f"{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"

    driver.save_screenshot(f"screenshots/{filename}")

    return filename