from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class RegisterPage(BasePage):

    LOGIN_LINK = (By.XPATH, "//a[contains(text(),'Signup / Login')]")

    NAME = (By.XPATH, "//input[@data-qa='signup-name']")

    EMAIL = (By.XPATH, "//input[@data-qa='signup-email']")

    SIGNUP_BUTTON = (
        By.XPATH,
        "//button[@data-qa='signup-button']"
    )

    def register(self,name,email):

        self.click(self.LOGIN_LINK)

        self.type(self.NAME,name)
        time.sleep(2)
        self.type(self.EMAIL,email)
        time.sleep(2)
        self.click(self.SIGNUP_BUTTON)
