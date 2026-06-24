from pages.home_page import HomePage
from pages.product_page import ProductPage
from utils.config import BASE_URL


def test_search_product(driver):

    driver.get(BASE_URL)

    home = HomePage(driver)

    product = ProductPage(driver)

    home.open_products()

    product.search_product(
        "Blue Top"
    )