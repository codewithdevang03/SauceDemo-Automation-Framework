from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class CheckoutPage(BasePage):

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")

    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")

    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def enter_information(self, first, last, zip_code):

        first_name = self.wait.until(
            EC.visibility_of_element_located(self.FIRST_NAME)
        )
        first_name.clear()
        first_name.send_keys(first)

        last_name = self.wait.until(
            EC.visibility_of_element_located(self.LAST_NAME)
        )
        last_name.clear()
        last_name.send_keys(last)

        postal = self.wait.until(
            EC.visibility_of_element_located(self.POSTAL_CODE)
        )
        postal.clear()
        postal.send_keys(zip_code)

    def continue_checkout(self):

        continue_btn = self.wait.until(
            EC.element_to_be_clickable(
                self.CONTINUE_BUTTON
            )
        )

        continue_btn.click()

        self.wait.until(
            lambda d: "checkout-step-two"
            in d.current_url
        )

    def finish_checkout(self):

        finish_btn = self.wait.until(
            EC.element_to_be_clickable(
                self.FINISH_BUTTON
            )
        )

        finish_btn.click()

        self.wait.until(
            lambda d: "checkout-complete"
            in d.current_url
        )

    # Alias methods
    def finish_order(self):
        self.finish_checkout()

    def get_complete_message(self):
        return self.get_text(
            self.COMPLETE_HEADER
        )

    def get_success_message(self):
        return self.get_complete_message()

    def get_error_message(self):
        try:
            return self.driver.find_element(
                *self.ERROR_MESSAGE
            ).text.strip()
        except:
            return ""