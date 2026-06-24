from pages.base_page import BasePage

class HomePage(BasePage):

    def open_products(self):

        self.driver.get(
            "https://automationexercise.com/products"
        )

        print("Products page opened")