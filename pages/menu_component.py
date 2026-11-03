from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage
from pages.login_page import LoginPage


class MenuComponent(BasePage):
    MENU_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "View menu")
    LOGIN_ITEM = (AppiumBy.ACCESSIBILITY_ID, "Login Menu Item")
    LOGOUT_ITEM = (AppiumBy.ACCESSIBILITY_ID, "Logout Menu Item")
    CONFIRM_LOGOUT_BUTTON = (AppiumBy.ID, "android:id/button1")

    def open(self) -> "MenuComponent":
        self.click(self.MENU_BUTTON)
        return self

    def open_login(self) -> LoginPage:
        self.open()
        self.click(self.LOGIN_ITEM)
        return LoginPage(self.driver)

    def logout_item_is_visible(self) -> bool:
        return self.visible_element(self.LOGOUT_ITEM).is_displayed()

    def logout(self) -> LoginPage:
        self.open()
        self.click(self.LOGOUT_ITEM)
        self.click(self.CONFIRM_LOGOUT_BUTTON)
        return LoginPage(self.driver)
