# Intuit QuickBooks Login Test Suite

This test suite provides comprehensive testing for the "Sign in with Intuit" functionality on the Plooto platform.

## Overview

The test suite includes:
- **IntuitLoginPage**: A locator class that handles all Intuit-related UI interactions
- **TestIntuitLogin**: A comprehensive test class with multiple test scenarios
- **Test Runner**: A simple script to run the tests

## Files Created

1. `locators/auth/intuit_login.py` - Locator class for Intuit login elements
2. `tests/SignIn/intuit_login.py` - Test suite for Intuit login functionality
3. `run_intuit_tests.py` - Test runner script
4. `INTUIT_LOGIN_TEST_README.md` - This documentation

## Test Scenarios

### 1. Basic Button Tests
- **test_intuit_sign_in_button_is_visible**: Verifies the "Sign in with Intuit" button is visible
- **test_intuit_sign_in_button_clickable**: Ensures the button is enabled and clickable

### 2. Popup Interaction Tests
- **test_click_intuit_sign_in_opens_popup**: Tests that clicking the button opens the Intuit popup and handles complete login flow
- **test_intuit_popup_elements_are_present**: Verifies popup contains expected elements (username field, continue button)

### 3. Login Flow Tests
- **test_intuit_login_flow_with_credentials**: Tests the complete login flow with credentials
- **test_intuit_login_with_invalid_credentials**: Tests error handling with invalid credentials

### 4. Popup Management Tests
- **test_intuit_popup_closes_properly**: Tests that the popup can be closed using Escape key

## How to Run the Tests

### Option 1: Using the Test Runner Script
```bash
# Run all Intuit login tests
python run_intuit_tests.py

# Run a specific test
python run_intuit_tests.py TestIntuitLogin::test_intuit_sign_in_button_is_visible
```

### Option 2: Using pytest directly
```bash
# Run all Intuit login tests
pytest tests/SignIn/intuit_login.py -v --headed

# Run a specific test
pytest tests/SignIn/intuit_login.py::TestIntuitLogin::test_intuit_sign_in_button_is_visible -v --headed
```

### Option 3: Using pytest with specific options
```bash
# Run with slower actions for debugging
pytest tests/SignIn/intuit_login.py -v --headed --slowmo=2000

# Run with increased timeout
pytest tests/SignIn/intuit_login.py -v --headed --timeout=60000
```

## Environment Variables

You can set these environment variables for testing with real credentials:

```bash
export INTUIT_USERNAME="your_intuit_username"
export INTUIT_PASSWORD="your_intuit_password"
```

If not set, some tests will be skipped or use default test credentials.

## Locator Class Features

The `IntuitLoginPage` class provides:

### Button Locators
- `intuit_sign_in_button`: Uses aria-label "Sign in with Intuit"
- `intuit_sign_in_button_by_class`: Uses CSS class ".intuitSignInButton"

### Popup Element Locators
- `intuit_popup_email`: Username input field (data-testid="IdentifierFirstInternationalUserIdInput")
- `intuit_popup_password`: Password input field (data-testid="currentPasswordInput")
- `intuit_popup_sign_in`: Sign in button (data-testid="passwordVerificationContinueButton")
- `intuit_popup_continue`: Continue button (data-testid="IdentifierFirstSubmitButton")

### Methods
- `click_intuit_sign_in()`: Clicks the Intuit sign-in button
- `click_intuit_sign_in_with_popup()`: Clicks the button and returns the popup page
- `wait_for_intuit_popup()`: Waits for the popup to appear
- `fill_intuit_credentials(email, password)`: Fills in login credentials
- `submit_intuit_login()`: Submits the login form
- `complete_intuit_login(email, password)`: Complete login flow

## Troubleshooting

### Common Issues

1. **Popup doesn't open**: The test includes fallback logic to handle different popup behaviors
2. **Element not found**: The locators use multiple selectors for better reliability
3. **Timeout issues**: Tests include appropriate wait times and error handling

### Debug Mode

To run tests in debug mode with slower actions:
```bash
pytest tests/SignIn/intuit_login.py -v --headed --slowmo=3000 --timeout=60000
```

### Manual Testing

You can also use the locator class for manual testing:
```python
from locators.auth.intuit_login import IntuitLoginPage

# In your test
intuit_login = IntuitLoginPage(page)
intuit_login.click_intuit_sign_in()
intuit_login.wait_for_intuit_popup()
# ... continue with your test logic
```

## Notes

- The tests are designed to be robust and handle different Intuit login flows
- Error handling is included for various scenarios
- The tests work with both popup and redirect-based Intuit authentication
- All tests include appropriate assertions and error messages

## Dependencies

Make sure you have the following installed:
- pytest
- playwright
- pytest-playwright

Install with:
```bash
pip install pytest playwright pytest-playwright
playwright install
```
