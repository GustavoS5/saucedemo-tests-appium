from decimal import Decimal

from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage
from pages.locators import money, resource_id


class CartPage(BasePage):
    def open(self) -> "CartPage":
        self.click((AppiumBy.ACCESSIBILITY_ID, "View cart"))
        self.wait.until(lambda _: self.text_of(resource_id("productTV")) == "My Cart")
        return self

    @property
    def product_name(self) -> str:
        return self.text_of(resource_id("titleTV"))

    @property
    def quantity(self) -> int:
        return int(self.text_of(resource_id("noTV")))

    @property
    def total(self) -> Decimal:
        return money(self.text_of(resource_id("totalPriceTV")))

    def increase_quantity(self) -> None:
        self.click(resource_id("plusIV"))

    def decrease_quantity(self) -> None:
        self.click(resource_id("minusIV"))

    def remove_item(self) -> None:
        self.click(resource_id("removeBt"))

    def proceed_to_checkout(self) -> None:
        self.click(resource_id("cartBt"))
