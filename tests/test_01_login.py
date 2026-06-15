from pages.login_page import LoginPage
from utils.config_reader import ConfigReader
from utils.logger import logger


def test_login(driver):

    logger.info("Login Test Started")

    login = LoginPage(driver)

    login.login(
        ConfigReader.get_username(),
        ConfigReader.get_password()
    )

    assert "inventory" in driver.current_url

    logger.info("Login Test Passed")