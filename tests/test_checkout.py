from pages.catalog_page import CatalogPage
from pages.checkout_page import CheckoutPage
from pages.locators import money


def test_shipping_requires_contact_and_address(checkout: CheckoutPage) -> None:
    checkout.submit()
    for field, expected in {
        "fullNameErrorTV": "Please provide your full name.",
        "address1ErrorTV": "Please provide your address.",
        "cityErrorTV": "Please provide your city.",
    }.items():
        assert checkout.text(field) == expected
    assert checkout.text("zipErrorTV").startswith("Please provide your zip")
    assert checkout.text("countryErrorTV").startswith("Please provide your")


def test_payment_requires_details(checkout: CheckoutPage) -> None:
    checkout.enter_shipping()
    checkout.submit()
    for field in ("nameErrorTV", "expirationDateErrorTV", "securityCodeErrorTV"):
        assert checkout.text(field) == "Value looks invalid."
    assert checkout.text("paymentBtn") == "Review Order"


def test_user_can_complete_checkout(checkout: CheckoutPage) -> None:
    checkout.enter_shipping()
    checkout.enter_payment()
    assert checkout.text("titleTV") == "Sauce Labs Backpack"
    assert checkout.text("itemNumberTV") == "1 Items"
    assert checkout.text("fullNameTV") == "Test Buyer"
    assert checkout.text("addressTV") == "123 Test Street"
    assert checkout.text("countryTV") == "Argentina, 1000"
    assert checkout.text("cardHolderTV") == "Test Buyer"
    # This APK adds $5.99 shipping to the $29.99 backpack.
    assert money(checkout.text("totalAmountTV")) == money("35.98")
    checkout.place_order()
    assert checkout.text("completeTV") == "Checkout Complete"
    assert checkout.text("thankYouTV") == "Thank you for your order"
    checkout.continue_shopping()
    CatalogPage(checkout.driver).wait_until_loaded()
