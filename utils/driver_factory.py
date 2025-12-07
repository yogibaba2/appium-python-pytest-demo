from utils.config import Config
from appium.options.common.base import AppiumOptions
from appium import webdriver
import os

class DriverFactory:
    def __init__(self):
        self.driver = None
        
    def create_driver(self):
        options = AppiumOptions()
        app_path = os.path.join(os.path.dirname(__file__), f"../apps/{Config.APP_PATH}")

        desired_caps = {
            'platformName': Config.PLATFORM_NAME,
            'appium:deviceName': Config.DEVICE_NAME,
            'appium:appPackage': Config.APP_PACKAGE,
            'appium:appActivity': Config.APP_ACTIVITY,
            'appium:app': app_path,
            'noReset': True,
            'fullReset': False
        }

        options.load_capabilities(desired_caps)

        self.driver = webdriver.Remote('http://localhost:4723/wd/hub', options=options)
        return self.driver

    def quit_driver(self):
        if self.driver:
            self.driver.quit()