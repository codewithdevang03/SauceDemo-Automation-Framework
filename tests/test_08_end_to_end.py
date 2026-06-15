from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_complete_purchase_flow(driver):

    # Login
    LoginPage(driver).login(
        "standard_user",
        "secret_sauce"
    )

    # Add Product
    products = ProductsPage(driver)
    products.add_product()

    # Open Cart
    products.open_cart()

    # Checkout
    cart = CartPage(driver)
    cart.click_checkout()

    # Checkout Information
    checkout = CheckoutPage(driver)

    checkout.enter_information(
        "Devang",
        "Chaudhary",
        "380001"
    )

    checkout.continue_checkout()

    checkout.finish_order()

    assert (
        checkout.get_success_message()
        == "Thank you for your order!"
    )