from pages.register_page import RegisterPage
from utils.config import BASE_URL

def test_register(driver):

    driver.get(BASE_URL)

    register = RegisterPage(driver)

    register.register(
        "Sakshi",
        "sakshi123@test.com"
    )