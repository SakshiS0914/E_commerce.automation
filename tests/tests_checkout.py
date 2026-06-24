from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.config import BASE_URL


def test_checkout(driver):

    driver.get(BASE_URL)

    home = HomePage(driver)
    product = ProductPage(driver)
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)

    home.open_products()

    assert "/products" in driver.current_url

    product.add_product_to_cart()

    cart.open_cart()

    checkout.proceed_checkout()

    assert "Register / Login" in driver.page_source