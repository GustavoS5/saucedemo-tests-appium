import json
from decimal import Decimal

from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage
from pages.locators import money, resource_id
from pages.product_page import ProductPage


class CatalogPage(BasePage):
    TITLE = resource_id("productTV")

    def wait_until_loaded(self) -> "CatalogPage":
        self.wait.until(lambda _: self.text_of(self.TITLE) == "Products")
        self.visible_element(resource_id("productRV"))
        return self

    def open_product(self, name: str) -> ProductPage:
        # Click the image inside the matching card; the title itself is not clickable.
        self.click(
            (
                AppiumBy.ANDROID_UIAUTOMATOR,
                f"new UiSelector().text({json.dumps(name)}).fromParent("
                'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/productIV"))',
            )
        )
        return ProductPage(self.driver).wait_until_loaded()

    def sort_by_price(self, descending: bool = False) -> None:
        self.click(resource_id("sortIV"))
        self.click(resource_id("priceDesCL" if descending else "priceAscCL"))
        self.wait_until_loaded()

    def visible_prices(self) -> list[Decimal]:
        return [
            money(element.text)
            for element in self.driver.find_elements(*resource_id("priceTV"))
            if element.is_displayed() and element.text
        ]
