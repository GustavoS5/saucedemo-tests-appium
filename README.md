# Sauce Demo Appium tests

Android UI tests for Sauce Labs My Demo App (`apps/mda-2.2.0-25.apk`), using Python, pytest, Appium, and page objects.

## Setup

1. Install Python 3.13+ and uv, Node.js and Appium, a JDK, and the Android SDK with an emulator. Configure `JAVA_HOME` and `ANDROID_HOME`, and put Android platform-tools on `PATH`.
2. Install the Android driver: `appium driver install uiautomator2`.
3. Run `uv sync --locked` in this directory.
4. Download the APK into the project folder as described below.
5. Start an Android virtual device (the local AVD is `Medium_Phone`). Check that `adb devices` reports it as `device`.
6. Start the server with `appium`.

### Download the app

The APK is downloaded separately. From the project root, run these PowerShell commands to create the `apps` folder and download Sauce Labs My Demo App version **2.2.0** from its official release:

```powershell
New-Item -ItemType Directory -Force -Path apps | Out-Null
Invoke-WebRequest -Uri "https://github.com/saucelabs/my-demo-app-android/releases/download/2.2.0/mda-2.2.0-25.apk" -OutFile "apps/mda-2.2.0-25.apk"
```

Alternatively, open the [official Sauce Labs 2.2.0 release](https://github.com/saucelabs/my-demo-app-android/releases/tag/2.2.0), download `mda-2.2.0-25.apk` from **Assets**, and place it in the project's `apps` folder. Choose the app APK, not `mda-androidTest-2.2.0-25.apk`.

The tests expect this exact path: `apps/mda-2.2.0-25.apk`. Appium installs it on the selected device when a test session starts.

## Run

```powershell
uv run pytest -v
uv run pytest tests/test_cart.py -v
uv run pytest tests/test_checkout.py -v
```

Defaults: Appium at `http://127.0.0.1:4723`, device `emulator-5554`. Override when needed:

```powershell
$env:ANDROID_UDID = "emulator-5554"
$env:APPIUM_SERVER_URL = "http://127.0.0.1:4723"
uv run pytest -v
```

Each test creates its own session and resets app state. Run sequentially on a single emulator; simultaneous Inspector sessions can interfere with automation. Failed tests save screenshots and screen XML under `screenshots/` (ignored by Git).

## Coverage

- Authentication: successful login, locked-out user, logout.
- Catalog: backpack details and visible product prices sorted in both directions.
- Cart: adding multiple units, changing quantity and totals, removing the final item.
- Checkout: required shipping and payment details, order review, demo order confirmation, return to catalog.

Checkout uses fictional shipping data and a demo card number inside the sample app. Catalog sort tests validate the visible viewport, not the entire scrolled catalog. Checkout totals reflect version 2.2.0's fixed sample shipping charge.

Driver capability reference: [Appium UiAutomator2 documentation](https://github.com/appium/appium-uiautomator2-driver). The fixture accepts the app's activity transition during startup instead of waiting exclusively for the brief splash activity.
