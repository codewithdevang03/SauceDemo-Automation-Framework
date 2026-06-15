from pages.login_page import LoginPage


def test_invalid_login(driver):

    login = LoginPage(driver)

    login.login(
        "standard_user",
        "wrong_password"
    )

    error = driver.find_element(
        "css selector",
        "[data-test='error']"
    ).text

    assert "Username and password do not match" in error