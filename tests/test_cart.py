from decimal import Decimal

from appium.webdriver.webdriver import WebDriver

from pages.cart_page import CartPage
from pages.catalog_page import CatalogPage
from pages.locators import resource_id

BACKPACK = "Sauce Labs Backpack"


def test_add_product_with_quantity_to_cart(driver: WebDriver) -> None:
    product = CatalogPage(driver).wait_until_loaded().open_product(BACKPACK)
    product.increase_quantity()
    product.add_to_cart()
    cart = CartPage(driver).open()
    assert cart.product_name == BACKPACK
    assert cart.quantity == 2
    assert cart.total == Decimal("59.98")


def test_cart_quantity_updates_total(cart_with_backpack: CartPage) -> None:
    cart = cart_with_backpack
    cart.increase_quantity()
    assert cart.quantity == 2
    assert cart.total == Decimal("59.98")
    cart.decrease_quantity()
    assert cart.quantity == 1
    assert cart.total == Decimal("29.99")


def test_remove_last_product_empties_cart(cart_with_backpack: CartPage) -> None:
    cart = cart_with_backpack
    cart.remove_item()
    cart.wait.until(lambda d: not d.find_elements(*resource_id("removeBt")))
    assert not cart.driver.find_elements(*resource_id("titleTV"))
    assert not cart.driver.find_elements(*resource_id("cartTV"))
