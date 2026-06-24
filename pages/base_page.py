from utils.wait_utils import WaitUtils
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.waits = WaitUtils(driver)


    def click(self, locator):

        element = WebDriverWait(
            self.driver,
            15
        ).until(
            EC.presence_of_element_located(locator)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            element
        )

        self.driver.execute_script(
            "arguments[0].click();",
            element
        )


    def type(self, locator, text):

        element = WebDriverWait(
            self.driver,
            15
        ).until(
            EC.visibility_of_element_located(locator)
        )

        element.clear()
        element.send_keys(text)