from pages.login_page import LoginPage
from utils.config import *

def test_login(driver):

    driver.get(BASE_URL)

    login = LoginPage(driver)

    login.login(
        EMAIL,
        PASSWORD
    )