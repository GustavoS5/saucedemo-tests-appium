from decimal import Decimal

from appium.webdriver.common.appiumby import AppiumBy

PREFIX = "com.saucelabs.mydemoapp.android:id/"


def resource_id(name: str) -> tuple[str, str]:
    return AppiumBy.ID, PREFIX + name


def money(text: str) -> Decimal:
    return Decimal(text.replace("$", "").replace(",", "").strip())
