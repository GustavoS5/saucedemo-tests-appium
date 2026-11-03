import os
import warnings
from collections.abc import Generator
from pathlib import Path

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.webdriver import WebDriver

from pages.catalog_page import CatalogPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.login_page import LoginPage
from pages.menu_component import MenuComponent

PROJECT_ROOT = Path(__file__).resolve().parent
APK_PATH = PROJECT_ROOT / "apps" / "mda-2.2.0-25.apk"


@pytest.fixture
def driver() -> Generator[WebDriver, None, None]:
    """Create a fresh Appium session and always close it after the test."""
    options = UiAutomator2Options().load_capabilities(
        {
            "platformName": "Android",
            "appium:automationName": "UiAutomator2",
            "appium:udid": os.getenv("ANDROID_UDID", "emulator-5554"),
            "appium:app": str(APK_PATH),
            "appium:appWaitActivity": "com.saucelabs.mydemoapp.android.view.activities.*",
        }
    )
    appium_server_url = os.getenv(
        "APPIUM_SERVER_URL",
        "http://127.0.0.1:4723",
    )
    mobile_driver = webdriver.Remote(appium_server_url, options=options)

    try:
        yield mobile_driver
    finally:
        mobile_driver.quit()


@pytest.fixture
def logged_in_driver(driver: WebDriver) -> WebDriver:
    """Provide a driver whose user is already logged in on the catalog."""
    login_page = MenuComponent(driver).open_login()
    login_page.login("bod@example.com", "10203040")
    CatalogPage(driver).wait_until_loaded()

    return driver


@pytest.fixture
def cart_with_backpack(driver: WebDriver) -> CartPage:
    """One backpack in a fresh, unauthenticated cart."""
    CatalogPage(driver).wait_until_loaded().open_product("Sauce Labs Backpack").add_to_cart()
    return CartPage(driver).open()


@pytest.fixture
def checkout(cart_with_backpack: CartPage) -> CheckoutPage:
    """Reach shipping through the same login gate a shopper uses."""
    cart_with_backpack.proceed_to_checkout()
    LoginPage(cart_with_backpack.driver).login("bod@example.com", "10203040")
    return CheckoutPage(cart_with_backpack.driver).wait_for_shipping()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture diagnostics before fixture teardown, including setup failures."""
    outcome = yield
    report = outcome.get_result()
    if not report.failed:
        return
    mobile_driver = item.funcargs.get("driver")
    if mobile_driver is None:
        return
    destination = PROJECT_ROOT / "screenshots"
    destination.mkdir(exist_ok=True)
    name = item.name.replace("[", "_").replace("]", "")
    for suffix, capture in (
            ("png", lambda path: mobile_driver.save_screenshot(str(path))),
            ("xml", lambda path: path.write_text(mobile_driver.page_source, encoding="utf-8")),
    ):
        try:
            capture(destination / f"{name}-{report.when}.{suffix}")
        except Exception as error:
            warnings.warn(f"Could not capture {suffix} diagnostics: {error}")
