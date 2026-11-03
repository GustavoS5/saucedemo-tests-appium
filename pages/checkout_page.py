from pages.base_page import BasePage
from pages.locators import resource_id


class CheckoutPage(BasePage):
    def wait_for_shipping(self) -> "CheckoutPage":
        self.visible_element(resource_id("fullNameET"))
        return self

    def submit(self) -> None:
        self.click(resource_id("paymentBtn"))

    def enter_shipping(self) -> None:
        for field, value in {
            "fullNameET": "Test Buyer", "address1ET": "123 Test Street",
            "cityET": "Buenos Aires", "zipET": "1000", "countryET": "Argentina",
        }.items():
            self.type(resource_id(field), value)
        if self.driver.is_keyboard_shown():
            self.driver.hide_keyboard()
        self.submit()
        self.visible_element(resource_id("cardNumberET"))

    def enter_payment(self) -> None:
        for field, value in {
            "nameET": "Test Buyer", "cardNumberET": "4111111111111111",
            "expirationDateET": "12/30", "securityCodeET": "123",
        }.items():
            self.type(resource_id(field), value)
        if self.driver.is_keyboard_shown():
            self.driver.hide_keyboard()
        self.submit()
        self.wait.until(lambda _: self.text_of(resource_id("enterShippingAddressTV"))
                                  == "Review your order")

    def text(self, field: str) -> str:
        return self.text_of(resource_id(field))

    def place_order(self) -> None:
        self.submit()
        self.visible_element(resource_id("completeTV"))

    def continue_shopping(self) -> None:
        self.click(resource_id("shoopingBt"))
