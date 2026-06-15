from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from utils.config_reader import ConfigReader


def test_product_price(driver):

    login = LoginPage(driver)

    login.login(
        ConfigReader.get_username(),
        ConfigReader.get_password()
    )

    price = driver.find_element(
        By.CLASS_NAME,
        "inventory_item_price"
    ).text

    assert "$" in price