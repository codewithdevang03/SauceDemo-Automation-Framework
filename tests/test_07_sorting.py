from pages.login_page import LoginPage
from pages.products_page import ProductsPage


class TestSorting:

    def test_sort_name_a_to_z(self, driver):
        LoginPage(driver).login("standard_user", "secret_sauce")

        product = ProductsPage(driver)

        product.sort_a_to_z()

        names = product.get_product_names()

        assert names == sorted(names)

    def test_sort_name_z_to_a(self, driver):
        LoginPage(driver).login("standard_user", "secret_sauce")

        product = ProductsPage(driver)

        product.sort_z_to_a()

        names = product.get_product_names()

        assert names == sorted(names, reverse=True)

    def test_sort_price_low_to_high(self, driver):
        LoginPage(driver).login("standard_user", "secret_sauce")

        product = ProductsPage(driver)

        product.sort_low_to_high()

        prices = product.get_product_prices()

        assert prices == sorted(prices)

    def test_sort_price_high_to_low(self, driver):
        LoginPage(driver).login("standard_user", "secret_sauce")

        product = ProductsPage(driver)

        product.sort_high_to_low()

        prices = product.get_product_prices()

        assert prices == sorted(prices, reverse=True)