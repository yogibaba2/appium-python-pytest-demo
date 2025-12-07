import sys
import os

# Add parent directory to sys.path for module imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Contents of /mobile-test-automation/mobile-test-automation/tests/conftest.py

# import pytest
# from utils.driver_factory import DriverFactory

# @pytest.fixture(scope="session")
# def driver():
#     # driver = DriverFactory.create_driver()
#     yield driver
#     driver.quit()

# @pytest.fixture(autouse=True)
# def setup_and_teardown(driver):
#     # Setup code can be added here if needed
#     yield
    # Teardown code can be added here if needed