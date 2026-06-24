from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

from utils.config import BASE_URL


def test_full_ecommerce_flow(driver):

    driver.get(BASE_URL)

    home = HomePage(driver)
    product = ProductPage(driver)
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)

    home.open_products()

    product.add_product_to_cart()

    product.go_to_cart()

    assert cart.is_product_present()

    checkout.checkout()

    assert (
        "checkout" in driver.page_source.lower()
        or "register" in driver.page_source.lower()
        or "login" in driver.page_source.lower()
    )