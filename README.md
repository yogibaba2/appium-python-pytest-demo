# Appium Python Pytest Demo

A comprehensive test automation framework for mobile app testing using Appium, Python, and Pytest. This project demonstrates best practices for mobile test automation including the Page Object Model pattern and pytest fixtures.

## Project Structure

```
appium-python-pytest-demo/
├── apps/                    # Mobile application binaries (.apk, .ipa, etc.)
├── pages/                   # Page Object Model classes
│   ├── __init__.py
│   ├── base_page.py        # Base page class with common methods
│   └── home_page.py        # Home page specific actions and assertions
├── tests/                  # Test cases
│   ├── conftest.py         # Pytest configuration and fixtures
│   ├── test_sample.py      # Sample test cases
│   └── __pycache__/        # Pytest cache
├── utils/                  # Utility modules
│   ├── __init__.py
│   ├── config.py          # Configuration settings (device, server, timeouts)
│   └── driver_factory.py   # Appium driver initialization
├── pytest.ini              # Pytest configuration
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Prerequisites

- Python 3.7 or higher
- Appium Server 1.22.0 or higher
- Node.js (for running Appium)
- Android SDK (for Android testing) or Xcode (for iOS testing)
- Connected physical device or emulator/simulator

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd appium-python-pytest-demo
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start Appium Server:**
   ```bash
   appium
   ```

## Configuration

Edit `utils/config.py` to configure your test environment:

- **Platform**: Android or iOS
- **Device Name**: Your device or emulator name
- **Platform Version**: OS version
- **App Path**: Path to your mobile application binary
- **Appium URL**: Appium server address (default: http://localhost:4723)

## Running Tests

**Run all tests:**
```bash
pytest
```

**Run specific test file:**
```bash
pytest tests/test_sample.py
```

**Run with verbose output:**
```bash
pytest -v
```

**Run with specific markers:**
```bash
pytest -m <marker_name>
```

**Run with custom configuration:**
```bash
pytest --config=<config_file>
```

## Page Object Model

This framework follows the Page Object Model (POM) pattern for better maintainability and reusability:

### Base Page (`pages/base_page.py`)
Contains common methods shared across all pages:
- Element finding and interactions
- Clicking elements
- Entering text
- Waiting for elements
- Screenshots and logging

### Page Classes
Individual page classes (e.g., `home_page.py`) inherit from `BasePage` and implement:
- Page-specific locators
- Page-specific actions
- Page-specific assertions

## Utilities

### Driver Factory (`utils/driver_factory.py`)
Handles Appium driver initialization:
- Supports multiple platforms (Android, iOS)
- Manages desired capabilities
- Creates and closes driver instances

### Configuration (`utils/config.py`)
Centralized configuration management:
- Device and platform settings
- Server URLs and ports
- Timeouts and waits
- Application paths

## Writing Tests

1. **Create a page class** in `pages/` that inherits from `BasePage`
2. **Define locators** as class variables using Appium locators
3. **Implement page actions** as methods
4. **Write tests** in `tests/` using page objects
5. **Use pytest fixtures** from `conftest.py` for setup/teardown

Example test structure:
```python
def test_example(driver):
    home_page = HomePage(driver)
    home_page.click_login_button()
    home_page.verify_login_successful()
```

## Contributing

1. Follow the Page Object Model pattern
2. Use descriptive test names starting with `test_`
3. Leverage pytest fixtures for test setup and teardown
4. Add docstrings to page methods
5. Update this README for new features

## Troubleshooting

- **Appium connection issues**: Ensure Appium server is running
- **Element not found**: Check locators in page classes and device state
- **Timeout errors**: Increase wait timeouts in `config.py`
- **Device issues**: Verify device is connected with `adb devices` (Android)

## License

This project is provided as-is for educational and testing purposes.