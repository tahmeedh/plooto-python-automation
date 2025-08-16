# Plooto Python Test Automation

A comprehensive test automation framework for the Plooto platform using Python, Playwright, and Pytest. This project includes specialized testing for Intuit QuickBooks integration and other key platform features.

## 🚀 Features

- **Intuit QuickBooks Integration Testing**: Complete test suite for "Sign in with Intuit" functionality
- **DOM Analysis & Error Handling**: Advanced error collection with DOM content analysis
- **Page Object Model**: Well-structured locator classes for maintainable tests
- **Popup Handling**: Robust popup and new tab handling for third-party integrations
- **Environment Variable Support**: Secure credential management
- **Comprehensive Test Coverage**: Multiple test scenarios and edge cases

## 📁 Project Structure

```
PlootoPython/
├── locators/                 # Page Object Model locators
│   ├── auth/
│   │   ├── login.py         # Standard login locators
│   │   └── intuit_login.py  # Intuit-specific locators
│   ├── clients/
│   └── select_your_company.py
├── tests/                   # Test suites
│   ├── SignIn/
│   │   ├── intuit_login.py  # Intuit login tests
│   │   ├── login.py         # Standard login tests
│   │   └── createPassword.py
│   ├── clients/
│   ├── Products/
│   └── misc/
├── helpers/                 # Utility functions
├── DomAnalyzerLLM/         # DOM analysis tools
├── requirements.txt        # Python dependencies
├── playwright.config.py    # Playwright configuration
├── run_intuit_tests.py     # Test runner script
└── INTUIT_LOGIN_TEST_README.md  # Detailed Intuit testing guide
```

## 🛠️ Setup & Installation

### Prerequisites
- Python 3.8+
- pip
- Git

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <your-github-repo-url>
   cd PlootoPython
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers**
   ```bash
   playwright install
   ```

## 🧪 Running Tests

### Quick Start
```bash
# Run all Intuit login tests
python run_intuit_tests.py

# Run specific test
python run_intuit_tests.py TestIntuitLogin::test_intuit_sign_in_button_is_visible
```

### Using pytest directly
```bash
# Run all tests
pytest tests/ -v

# Run Intuit tests only
pytest tests/SignIn/intuit_login.py -v --headed

# Run with browser visible
pytest tests/SignIn/intuit_login.py -v --headed
```

## 🔐 Environment Variables

For Intuit QuickBooks testing, set these environment variables:

```bash
export INTUIT_USERNAME="your_intuit_username"
export INTUIT_PASSWORD="your_intuit_password"
```

## 📊 Test Results & Error Handling

The framework includes advanced error handling that automatically:

- **Collects DOM content** when tests fail
- **Creates timestamped folders** for each test run
- **Saves detailed JSON files** with page analysis
- **Captures element properties** for debugging

Test results are saved in `test_results_YYYYMMDD_HHMMSS/` folders.

## 🎯 Key Test Suites

### Intuit QuickBooks Integration
- Button visibility and clickability
- Popup handling and authentication
- Complete login flow with credentials
- Error handling for invalid credentials
- Popup management and closing

### Standard Login
- Email/password authentication
- Form validation
- Error message handling

### Client Management
- Add client functionality
- Company selection

## 🔧 Configuration

### Playwright Configuration
The `playwright.config.py` file contains browser and test configuration settings.

### Test Configuration
Tests use pytest fixtures and the `conftest.py` file for shared setup.

## 📚 Documentation

- **[Intuit Login Test Guide](INTUIT_LOGIN_TEST_README.md)**: Detailed guide for Intuit QuickBooks testing
- **Code Comments**: Comprehensive inline documentation
- **Test Descriptions**: Each test includes detailed descriptions

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For issues and questions:
1. Check the test results folders for detailed error analysis
2. Review the Intuit Login Test README for specific guidance
3. Open an issue on GitHub with detailed error information

## 🔄 Recent Updates

- Added comprehensive Intuit QuickBooks integration testing
- Implemented advanced DOM analysis and error collection
- Enhanced popup handling for third-party integrations
- Added environment variable support for secure credential management
