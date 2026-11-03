from appium.webdriver.webdriver import WebDriver

from pages.menu_component import MenuComponent

VALID_USERNAME = "bod@example.com"
LOCKED_OUT_USERNAME = "alice@example.com"
PASSWORD = "10203040"


def test_user_can_log_in(driver: WebDriver) -> None:
    menu = MenuComponent(driver)
    login_page = menu.open_login()

    login_page.login(VALID_USERNAME, PASSWORD)

    menu.open()
    assert menu.logout_item_is_visible(), (
        "Logout menu item is not displayed after login"
    )


def test_locked_out_user_sees_error(driver: WebDriver) -> None:
    login_page = MenuComponent(driver).open_login()

    login_page.login(LOCKED_OUT_USERNAME, PASSWORD)

    assert login_page.locked_out_error() == (
        "Sorry this user has been locked out."
    )
