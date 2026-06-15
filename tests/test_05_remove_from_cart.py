from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from utils.config_reader import ConfigReader

def test_remove_from_cart(driver):

    login = LoginPage(driver)

    login.login(
        ConfigReader.get_username(),
        ConfigReader.get_password()
    )

    products = ProductsPage(driver)

    products.add_product()

    driver.find_element(
        "id",
        "remove-sauce-labs-backpack"
    ).click()

    assert "Add to cart" in driver.page_source