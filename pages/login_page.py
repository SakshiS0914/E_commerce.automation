from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time
class LoginPage(BasePage):

    LOGIN_LINK = (By.XPATH, "//a[contains(text(),'Signup / Login')]")

    EMAIL = (By.XPATH, "//input[@data-qa='login-email']")
    PASSWORD = (By.XPATH, "//input[@data-qa='login-password']")

    LOGIN_BUTTON = (By.XPATH, "//button[@data-qa='login-button']")

    def login(self,email,password):

        self.click(self.LOGIN_LINK)

        self.type(self.EMAIL,email)
        time.sleep(2)
        self.type(self.PASSWORD,password)
        time.sleep(2)
        self.click(self.LOGIN_BUTTON)