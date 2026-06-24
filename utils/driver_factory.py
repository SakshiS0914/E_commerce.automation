from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def get_driver():

    options = webdriver.ChromeOptions()

    # Disable notifications
    options.add_argument("--disable-notifications")

    # Disable popup blocking issues
    options.add_argument("--disable-popup-blocking")

    # Disable ads
    options.add_argument("--disable-blink-features=AutomationControlled")

    # Ad blocking preferences
    prefs = {
        "profile.default_content_setting_values.notifications": 2,
        "profile.managed_default_content_settings.images": 1
    }

    options.add_experimental_option(
        "prefs",
        prefs
    )

    driver = webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        ),
        options=options
    )

    driver.maximize_window()

    return driver