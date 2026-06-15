from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.config_reader import ConfigReader


def test_checkout(driver):

    login = LoginPage(driver)
    login.login(
        ConfigReader.get_username(),
        ConfigReader.get_password()
    )

    products = ProductsPage(driver)
    products.add_product()
    products.open_cart()

    cart = CartPage(driver)
    cart.click_checkout()

    checkout = CheckoutPage(driver)
    checkout.enter_information("Devang", "Chaudhary", "304050")
    checkout.continue_checkout()
    checkout.finish_checkout()

    assert "checkout-complete" in driver.current_url