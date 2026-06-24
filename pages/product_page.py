from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProductPage(BasePage):

    PRODUCT_CARD = (
        By.CSS_SELECTOR,
        ".product-image-wrapper"
    )

    ADD_TO_CART = (
        By.XPATH,
        "(//a[contains(@class,'add-to-cart')])[1]"
    )

    VIEW_CART = (
        By.XPATH,
        "//u[text()='View Cart']"
    )

    def add_product_to_cart(self):

        product = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                self.PRODUCT_CARD
            )
        )

        ActionChains(self.driver).move_to_element(
            product
        ).perform()

        add_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                self.ADD_TO_CART
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            add_btn
        )

        print("PRODUCT ADDED")

    def go_to_cart(self):

        view_cart = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                self.VIEW_CART
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            view_cart
        )

        print("CART OPENED")