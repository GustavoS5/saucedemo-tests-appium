from appium.webdriver.webdriver import WebDriver

from pages.menu_component import MenuComponent


def test_user_can_log_out(logged_in_driver: WebDriver) -> None:
    login_page = MenuComponent(logged_in_driver).logout()

    assert login_page.is_loaded(), "Login screen is not displayed after logout"
