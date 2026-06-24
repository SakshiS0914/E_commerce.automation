from selenium import webdriver
import pytest

@pytest.fixture
def driver():

    options = webdriver.ChromeOptions()

    options.add_argument("--disable-popup-blocking")
    options.add_argument("--disable-notifications")

    driver = webdriver.Chrome(options=options)

    driver.maximize_window()

    yield driver

    driver.quit()