from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from utils.config_reader import ConfigReader
import pytest
import os


@pytest.fixture
def driver():

    browser = ConfigReader.get_browser()

    if browser.lower() == "chrome":

        options = webdriver.ChromeOptions()

        options.add_argument("--incognito")

        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False
        }

        options.add_experimental_option("prefs", prefs)

        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )

    else:
        raise Exception(f"Browser '{browser}' not supported")

    driver.maximize_window()

    driver.get(ConfigReader.get_base_url())

    yield driver

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs["driver"]

        os.makedirs("screenshots", exist_ok=True)

        driver.save_screenshot(
            f"screenshots/{item.name}.png"
        )