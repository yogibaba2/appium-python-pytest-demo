import pytest
from utils.driver_factory import DriverFactory
from appium.webdriver.common.appiumby import AppiumBy

@pytest.fixture(scope="module")
def driver():
   
    driver = DriverFactory().create_driver()
    yield driver
    driver.quit()

def test_valid_login(driver):
    title = driver.find_element(by=AppiumBy.ID, value="com.lambdatest.proverbial:id/Textbox")
    assert title.is_displayed()
    assert title.get_attribute("text") == "Hello! Welcome to lambdatest Sample App called Proverbial"

    driver.find_element(by=AppiumBy.ID, value="com.lambdatest.proverbial:id/Text").click()
    assert title.get_attribute("text") == "Proverbial"