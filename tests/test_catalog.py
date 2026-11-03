from decimal import Decimal

import pytest
from appium.webdriver.webdriver import WebDriver

from pages.catalog_page import CatalogPage

BACKPACK = "Sauce Labs Backpack"


def test_catalog_opens_product_details(driver: WebDriver) -> None:
    product = CatalogPage(driver).wait_until_loaded().open_product(BACKPACK)
    assert product.name == BACKPACK
    assert product.price == Decimal("29.99")


@pytest.mark.parametrize("descending", [False, True], ids=["ascending", "descending"])
def test_catalog_sorts_visible_prices(driver: WebDriver, descending: bool) -> None:
    catalog = CatalogPage(driver).wait_until_loaded()
    catalog.sort_by_price(descending)
    prices = catalog.visible_prices()
    assert len(prices) >= 2, "Expected multiple visible products"
    assert prices[0] == Decimal("49.99" if descending else "7.99")
    assert prices == sorted(prices, reverse=descending)
