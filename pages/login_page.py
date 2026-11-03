from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.webdriver import WebDriver

from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_INPUT = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/nameET",
    )
    PASSWORD_INPUT = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/passwordET",
    )
    LOGIN_BUTTON = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/loginBtn",
    )
    LOCKED_OUT_ERROR = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/passwordErrorTV",
    )

    def __init__(self, driver: WebDriver) -> None:
        super().__init__(driver)
        self.visible_element(self.USERNAME_INPUT)

    def login(self, username: str, password: str) -> None:
        self.type(self.USERNAME_INPUT, username)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def locked_out_error(self) -> str:
        return self.text_of(self.LOCKED_OUT_ERROR)

    def is_loaded(self) -> bool:
        return self.visible_element(self.USERNAME_INPUT).is_displayed()
