from decimal import Decimal

from pages.base_page import BasePage
from pages.locators import money, resource_id


class ProductPage(BasePage):
    def wait_until_loaded(self) -> "ProductPage":
        self.visible_element(resource_id("cartBt"))
        return self

    @property
    def name(self) -> str:
        return self.text_of(resource_id("productTV"))

    @property
    def price(self) -> Decimal:
        return money(self.text_of(resource_id("priceTV")))

    def increase_quantity(self) -> None:
        self.click(resource_id("plusIV"))

    def add_to_cart(self) -> None:
        self.click(resource_id("cartBt"))
