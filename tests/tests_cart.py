from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from utils.config import BASE_URL


def test_add_product_to_cart(driver):

    driver.get(BASE_URL)

    home = HomePage(driver)
    product = ProductPage(driver)
    cart = CartPage(driver)

    home.open_products()

    product.add_product_to_cart()

    product.go_to_cart()

    assert cart.is_product_present()