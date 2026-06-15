from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class ProductsPage(BasePage):

    # Cart
    ADD_TO_CART_BTN = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")

    # Sorting
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")

    # Products
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    PRODUCTS = (By.CLASS_NAME, "inventory_item")

    def add_product(self):
        self.click(self.ADD_TO_CART_BTN)

    def open_cart(self):
        self.click(self.CART_ICON)

    # -------------------
    # Product Details
    # -------------------

    def get_total_products(self):
        return len(
            self.driver.find_elements(*self.PRODUCTS)
        )

    def get_product_names(self):
        products = self.driver.find_elements(
            *self.PRODUCT_NAMES
        )

        return [p.text for p in products]

    def get_product_prices(self):
        prices = self.driver.find_elements(
            *self.PRODUCT_PRICES
        )

        return [
            float(price.text.replace("$", ""))
            for price in prices
        ]

    # -------------------
    # Sorting Functions
    # -------------------

    def sort_a_to_z(self):
        Select(
            self.driver.find_element(
                *self.SORT_DROPDOWN
            )
        ).select_by_visible_text(
            "Name (A to Z)"
        )

    def sort_z_to_a(self):
        Select(
            self.driver.find_element(
                *self.SORT_DROPDOWN
            )
        ).select_by_visible_text(
            "Name (Z to A)"
        )

    def sort_low_to_high(self):
        Select(
            self.driver.find_element(
                *self.SORT_DROPDOWN
            )
        ).select_by_visible_text(
            "Price (low to high)"
        )

    def sort_high_to_low(self):
        Select(
            self.driver.find_element(
                *self.SORT_DROPDOWN
            )
        ).select_by_visible_text(
            "Price (high to low)"
        )