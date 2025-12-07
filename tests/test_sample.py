import pytest

from appium import webdriver
from appium.options.common.base import AppiumOptions
from appium.webdriver.common.appiumby import AppiumBy
import os

@pytest.fixture(scope="module")
def driver():
    options = AppiumOptions()
    app_path = os.path.join(os.path.dirname(__file__), "../apps/proverbial_android.apk")
    
    options.load_capabilities({
        "appium:udid": "emulator-5554",
        "appium:automationName": "uiautomator2",
        "platformName": "android",
        "appium:appPackage": "com.lambdatest.proverbial",
        "appium:appActivity": "com.lambdatest.proverbial.MainActivity",
        "appium:app": app_path,
    })

    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    yield driver
    driver.quit()

def test_valid_login(driver):
    title = driver.find_element(by=AppiumBy.ID, value="com.lambdatest.proverbial:id/Textbox")
    assert title.is_displayed()
    assert title.get_attribute("text") == "Hello! Welcome to lambdatest Sample App called Proverbial"

    driver.find_element(by=AppiumBy.ID, value="com.lambdatest.proverbial:id/Text").click()
    assert title.get_attribute("text") == "Proverbial"