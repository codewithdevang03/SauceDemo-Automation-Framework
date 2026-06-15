from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from utils.config_reader import ConfigReader


def test_add_to_cart(driver):

    login_page = LoginPage(driver)

    login_page.login(
        ConfigReader.get_username(),
        ConfigReader.get_password()
    )

    product_page = ProductsPage(driver)

    product_page.add_product()
    product_page.open_cart()

    assert "cart" in driver.current_url