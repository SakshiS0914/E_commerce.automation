from pages.base_page import BasePage
from selenium.webdriver.common.by import By


class CartPage(BasePage):

    PRODUCT_ROW = (
        By.XPATH,
        "//tr[contains(@id,'product')]"
    )

    def is_product_present(self):

        products = self.driver.find_elements(
            *self.PRODUCT_ROW
        )

        print("Products in cart:", len(products))

        return len(products) > 0