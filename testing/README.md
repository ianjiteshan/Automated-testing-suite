# Automated Web Testing Suite

A comprehensive automation testing framework for e-commerce web applications, featuring Selenium WebDriver UI tests, JMeter performance testing, Jenkins CI/CD integration, and Allure reporting.

## 📋 Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Running Tests](#running-tests)
- [Test Structure](#test-structure)
- [Page Object Model](#page-object-model)
- [Performance Testing](#performance-testing)
- [CI/CD Integration](#cicd-integration)
- [Reporting](#reporting)
- [Troubleshooting](#troubleshooting)

## 🎯 Overview

This testing suite provides a complete automation framework for testing e-commerce applications. It includes:

- **40+ UI test cases** covering login, products, cart, and checkout flows
- **Page Object Model (POM)** for maintainable test code
- **JMeter load testing** with 50-100 virtual users
- **Jenkins CI/CD pipeline** for automated test execution
- **Allure & HTML reporting** for comprehensive test visibility

## 🏗️ Architecture

```
automated-testing-suite/
├── testing/
│   ├── src/
│   │   ├── pages/              # Page Object Model classes
│   │   │   ├── base_page.py
│   │   │   ├── home_page.py
│   │   │   ├── login_page.py
│   │   │   ├── products_page.py
│   │   │   ├── cart_page.py
│   │   │   └── checkout_page.py
│   │   ├── tests/              # Test cases
│   │   │   ├── conftest.py
│   │   │   ├── test_login.py
│   │   │   ├── test_products.py
│   │   │   ├── test_cart.py
│   │   │   └── test_checkout.py
│   │   └── utils/              # Utilities
│   │       ├── driver_setup.py
│   │       ├── logger.py
│   │       └── test_data.json
│   ├── jmeter/
│   │   └── load_test_plan.jmx
│   ├── reports/                # Test reports
│   │   ├── allure-results/
│   │   ├── allure-report/
│   │   └── jmeter_report/
│   ├── requirements.txt
│   ├── pytest.ini
│   └── .env
├── Jenkinsfile
└── README.md
```

## ✨ Features

### UI Testing
- **Login Tests**: Valid/invalid credentials, error handling, forgot password
- **Product Tests**: Listing, filtering, search, sorting, add to cart
- **Cart Tests**: Add/remove items, quantity updates, total calculation
- **Checkout Tests**: Address entry, payment methods, order placement

### Page Object Model
- Centralized locators and methods
- Reusable page components
- Easy maintenance and updates
- Clear separation of concerns

### Performance Testing
- Load simulation with 50-100 virtual users
- Response time assertions (< 2 seconds)
- Success rate assertions (> 95%)
- Key endpoint testing

### Reporting
- **Allure Reports**: Interactive HTML reports with screenshots
- **HTML Reports**: Pytest HTML reports with detailed results
- **JMeter Reports**: Performance metrics and graphs

## 📦 Prerequisites

- Python 3.8+
- Chrome/Chromium browser
- ChromeDriver (auto-downloaded by webdriver-manager)
- JMeter (optional, for performance testing)
- Jenkins (optional, for CI/CD)

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd automated-testing-suite/testing
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
```bash
# Edit .env file with your test configuration
BASE_URL=http://localhost:3000
HEADLESS=false
IMPLICIT_WAIT=10
EXPLICIT_WAIT=15
```

## 🧪 Running Tests

### Run All Tests
```bash
pytest src/tests/ -v
```

### Run Specific Test File
```bash
pytest src/tests/test_login.py -v
```

### Run Specific Test Class
```bash
pytest src/tests/test_login.py::TestLogin -v
```

### Run Specific Test Case
```bash
pytest src/tests/test_login.py::TestLogin::test_login_valid_credentials -v
```

### Run Tests by Marker
```bash
pytest -m smoke              # Run smoke tests
pytest -m regression         # Run regression tests
pytest -m sanity            # Run sanity tests
```

### Run Tests with Allure Report
```bash
pytest src/tests/ --alluredir=reports/allure-results
allure serve reports/allure-results
```

### Run Tests with HTML Report
```bash
pytest src/tests/ --html=reports/test_report.html --self-contained-html
```

### Run Tests in Headless Mode
```bash
# Modify .env file:
HEADLESS=true
pytest src/tests/ -v
```

## 📄 Test Structure

### Test Organization
- **test_login.py**: Authentication and login functionality (8 tests)
- **test_products.py**: Product listing, filtering, search (8 tests)
- **test_cart.py**: Shopping cart operations (7 tests)
- **test_checkout.py**: Checkout and order placement (10 tests)

### Test Markers
- `@pytest.mark.smoke`: Critical functionality tests
- `@pytest.mark.regression`: Comprehensive feature tests
- `@pytest.mark.sanity`: Basic functionality tests
- `@pytest.mark.ui`: UI interaction tests

### Test Data
Test data is stored in `src/utils/test_data.json`:
```json
{
  "users": {
    "valid_user": {
      "email": "testuser@example.com",
      "password": "TestPassword123!"
    }
  },
  "products": {...},
  "checkout": {...}
}
```

## 🎭 Page Object Model

### Base Page
All page objects inherit from `BasePage` which provides:
- Element finding and waiting
- Click, send_keys, get_text operations
- Element visibility checks
- Screenshot capture

### Example Page Object
```python
from src.pages.base_page import BasePage
from selenium.webdriver.common.by import By

class LoginPage(BasePage):
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    
    def login(self, email, password):
        self.send_keys(self.EMAIL_INPUT, email)
        self.send_keys(self.PASSWORD_INPUT, password)
        self.click_element(self.LOGIN_BUTTON)
```

### Example Test
```python
def test_login_valid_credentials(self, login_page, base_url, test_data):
    login_page.navigate_to_login(base_url)
    valid_user = test_data["users"]["valid_user"]
    login_page.login(valid_user["email"], valid_user["password"])
    assert login_page.is_logout_visible()
```

## ⚡ Performance Testing

### JMeter Test Plan
The JMeter test plan (`jmeter/load_test_plan.jmx`) includes:
- **Thread Group**: 50 virtual users, 60-second ramp-up
- **HTTP Samplers**: Home, Products, Cart, Checkout pages
- **Assertions**: Response code 200, response time < 2 seconds
- **Listeners**: Results collection and reporting

### Running JMeter Tests
```bash
# Run JMeter test plan
jmeter -n -t jmeter/load_test_plan.jmx -l reports/jmeter_results.jtl -e -o reports/jmeter_report/

# View JMeter report
open reports/jmeter_report/index.html
```

### Performance Metrics
- **Response Time**: Average, min, max, 90th percentile
- **Throughput**: Requests per second
- **Error Rate**: Percentage of failed requests
- **Success Rate**: Percentage of successful requests

## 🔄 CI/CD Integration

### Jenkins Setup

#### 1. Install Jenkins Plugins
- Pipeline
- Allure Plugin
- HTML Publisher Plugin
- Git Plugin

#### 2. Create Pipeline Job
- Job Type: Pipeline
- Pipeline Script: Load from SCM
- SCM: Git
- Repository URL: Your repo URL
- Script Path: Jenkinsfile

#### 3. Configure Credentials
- GitHub credentials for repository access
- Test environment credentials if needed

### Jenkinsfile Stages
1. **Checkout**: Clone repository
2. **Setup Environment**: Install dependencies
3. **Run Selenium Tests**: Execute UI tests
4. **Run JMeter Tests**: Execute performance tests
5. **Generate Allure Report**: Create interactive reports
6. **Archive Reports**: Store test artifacts

### Build Triggers
- Poll SCM: `H H * * *` (daily)
- GitHub webhook: Trigger on push
- Manual trigger: Build on demand

## 📊 Reporting

### Allure Report
Interactive HTML report with:
- Test execution timeline
- Test results breakdown
- Screenshots and logs
- Trend analysis
- Defect tracking

```bash
# Generate Allure report
allure generate reports/allure-results -o reports/allure-report --clean

# Serve Allure report
allure serve reports/allure-results
```

### HTML Report
Pytest-generated HTML report with:
- Test results summary
- Detailed test information
- Pass/fail statistics
- Execution time

```bash
# Generate HTML report
pytest src/tests/ --html=reports/test_report.html --self-contained-html
```

### JMeter Report
Performance metrics report with:
- Response time graphs
- Throughput charts
- Error rate analysis
- Load distribution

## 🐛 Troubleshooting

### Common Issues

#### 1. ChromeDriver Not Found
```bash
# Solution: webdriver-manager auto-downloads, ensure internet connection
pip install --upgrade webdriver-manager
```

#### 2. Element Not Found
```python
# Solution: Increase wait time in .env
EXPLICIT_WAIT=20
```

#### 3. Tests Timeout
```bash
# Solution: Run with longer timeout
pytest src/tests/ --timeout=300
```

#### 4. Headless Mode Issues
```bash
# Solution: Run in non-headless mode for debugging
HEADLESS=false pytest src/tests/ -v
```

#### 5. Port Already in Use
```bash
# Solution: Change BASE_URL in .env or kill process
lsof -i :3000
kill -9 <PID>
```

### Debug Mode

Enable detailed logging:
```python
# In test file
import logging
logging.basicConfig(level=logging.DEBUG)
```

Take screenshots on failure:
```python
def test_example(self, page):
    try:
        # Test code
        pass
    except AssertionError:
        page.take_screenshot("failure_screenshot.png")
        raise
```

## 📚 Best Practices

### Test Writing
- Use descriptive test names
- Follow Arrange-Act-Assert pattern
- Use fixtures for setup/teardown
- Keep tests independent
- Use page objects for UI interactions

### Maintenance
- Update locators when UI changes
- Keep test data in JSON files
- Use logging for debugging
- Review and update tests regularly
- Document complex test scenarios

### Performance
- Use headless mode for CI/CD
- Parallelize test execution
- Optimize wait times
- Clean up test data
- Monitor test execution time

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review test logs in `logs/` directory
3. Check Allure reports for detailed information
4. Enable debug logging for more details

## 📝 License

This testing framework is provided as-is for automation testing purposes.

## 🎓 Additional Resources

- [Selenium Documentation](https://www.selenium.dev/documentation/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Allure Documentation](https://docs.qameta.io/allure/)
- [JMeter Documentation](https://jmeter.apache.org/usermanual/index.html)
- [Jenkins Documentation](https://www.jenkins.io/doc/)
