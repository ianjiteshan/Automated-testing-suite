# Automated Testing Suite - Complete Setup and Execution Guide

## 📖 Overview

This guide provides step-by-step instructions for setting up and executing the complete automated testing suite, including UI testing with Selenium, performance testing with JMeter, and CI/CD integration with Jenkins.

## 🏁 Quick Start

### 1. Setup Python Testing Environment

```bash
cd testing

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Run UI Tests

```bash
# Run all tests
pytest src/tests/ -v

# Run with Allure reporting
pytest src/tests/ --alluredir=reports/allure-results
allure serve reports/allure-results

# Run with HTML reporting
pytest src/tests/ --html=reports/test_report.html --self-contained-html
```

### 3. Run Performance Tests

```bash
# Run JMeter load test
jmeter -n -t jmeter/load_test_plan.jmx -l reports/jmeter_results.jtl -e -o reports/jmeter_report/

# View JMeter report
open reports/jmeter_report/index.html
```

## 🔧 Detailed Setup Instructions

### Prerequisites

- **Python**: 3.8 or higher
- **Chrome/Chromium**: Latest version
- **JMeter**: 5.5+ (optional, for performance testing)
- **Jenkins**: 2.300+ (optional, for CI/CD)
- **Git**: For version control

### Step 1: Environment Setup

```bash
# Navigate to testing directory
cd automated-testing-suite/testing

# Create Python virtual environment
python3 -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate

# On Windows:
venv\Scripts\activate

# Upgrade pip
pip install --upgrade pip

# Install all dependencies
pip install -r requirements.txt
```

### Step 2: Configure Test Environment

Edit `.env` file in the `testing/` directory:

```bash
# Base URL of the application under test
BASE_URL=http://localhost:3000

# Browser mode (true for headless, false for visible)
HEADLESS=false

# Implicit wait time in seconds
IMPLICIT_WAIT=10

# Explicit wait time in seconds
EXPLICIT_WAIT=15
```

### Step 3: Verify ChromeDriver Installation

The `webdriver-manager` package automatically downloads ChromeDriver:

```bash
# Test driver setup
python3 -c "from webdriver_manager.chrome import ChromeDriverManager; print(ChromeDriverManager().install())"
```

## 🧪 Running Tests

### Basic Test Execution

```bash
# Run all tests with verbose output
pytest src/tests/ -v

# Run tests with minimal output
pytest src/tests/ -q

# Run tests and stop on first failure
pytest src/tests/ -x

# Run tests with detailed output
pytest src/tests/ -vv
```

### Running Specific Tests

```bash
# Run specific test file
pytest src/tests/test_login.py -v

# Run specific test class
pytest src/tests/test_login.py::TestLogin -v

# Run specific test method
pytest src/tests/test_login.py::TestLogin::test_login_valid_credentials -v

# Run tests matching pattern
pytest src/tests/ -k "login" -v
```

### Running Tests by Marker

```bash
# Run smoke tests only
pytest -m smoke -v

# Run regression tests only
pytest -m regression -v

# Run sanity tests only
pytest -m sanity -v

# Run UI tests only
pytest -m ui -v

# Run multiple markers (OR logic)
pytest -m "smoke or regression" -v

# Run excluding markers
pytest -m "not slow" -v
```

### Advanced Test Execution

```bash
# Run tests in parallel (requires pytest-xdist)
pytest src/tests/ -n auto

# Run tests with timeout (requires pytest-timeout)
pytest src/tests/ --timeout=300

# Run tests and generate coverage report
pytest src/tests/ --cov=src --cov-report=html

# Run tests with custom markers
pytest src/tests/ -m "smoke and ui" -v

# Run tests with specific log level
pytest src/tests/ --log-cli-level=INFO -v
```

## 📊 Report Generation

### Allure Reports

```bash
# Run tests and generate Allure results
pytest src/tests/ --alluredir=reports/allure-results

# Generate Allure report from results
allure generate reports/allure-results -o reports/allure-report --clean

# Serve Allure report (opens in browser)
allure serve reports/allure-results

# View existing Allure report
open reports/allure-report/index.html
```

**Allure Report Features:**
- Test execution timeline
- Test results breakdown by status
- Screenshots and attachments
- Detailed test logs
- Trend analysis
- Defect tracking

### HTML Reports

```bash
# Run tests with HTML report generation
pytest src/tests/ --html=reports/test_report.html --self-contained-html

# View HTML report
open reports/test_report.html
```

**HTML Report Features:**
- Test results summary
- Detailed test information
- Pass/fail statistics
- Execution time breakdown
- Self-contained (no external dependencies)

### JMeter Performance Reports

```bash
# Run JMeter test plan
jmeter -n -t jmeter/load_test_plan.jmx -l reports/jmeter_results.jtl -e -o reports/jmeter_report/

# View JMeter report
open reports/jmeter_report/index.html
```

**JMeter Report Includes:**
- Response time graphs
- Throughput analysis
- Error rate charts
- Load distribution
- Performance metrics

## 🔄 CI/CD Integration with Jenkins

### Jenkins Setup

#### 1. Install Jenkins

```bash
# On Mac with Homebrew
brew install jenkins-lts

# On Linux (Ubuntu/Debian)
sudo apt-get install jenkins

# On Windows
# Download from https://www.jenkins.io/download/
```

#### 2. Install Required Plugins

1. Open Jenkins at `http://localhost:8080`
2. Go to **Manage Jenkins** → **Manage Plugins**
3. Install the following plugins:
   - Pipeline
   - Allure Plugin
   - HTML Publisher
   - Git Plugin
   - Email Extension Plugin

#### 3. Create Pipeline Job

1. Click **New Item**
2. Enter job name: `AutomatedTestingSuite`
3. Select **Pipeline**
4. Configure:
   - **Definition**: Pipeline script from SCM
   - **SCM**: Git
   - **Repository URL**: Your repository URL
   - **Script Path**: `Jenkinsfile`
5. Click **Save**

#### 4. Configure Build Triggers

- **Poll SCM**: `H H * * *` (daily)
- **GitHub webhook**: Trigger on push
- **Manual trigger**: Build on demand

### Running Jenkins Pipeline

```bash
# Trigger build manually
# 1. Open Jenkins dashboard
# 2. Click on job name
# 3. Click "Build Now"

# Or via command line
curl -X POST http://localhost:8080/job/AutomatedTestingSuite/build
```

### Jenkins Pipeline Stages

1. **Checkout**: Clone repository
2. **Setup Environment**: Install Python dependencies
3. **Run Selenium Tests**: Execute UI test suite
4. **Run JMeter Tests**: Execute performance tests
5. **Generate Allure Report**: Create interactive reports
6. **Archive Reports**: Store test artifacts

## 📝 Test Structure and Organization

### Test Files

```
src/tests/
├── conftest.py           # Pytest configuration and fixtures
├── test_login.py         # Login and authentication tests
├── test_products.py      # Product listing and filtering tests
├── test_cart.py          # Shopping cart operation tests
└── test_checkout.py      # Checkout and order placement tests
```

### Test Fixtures (conftest.py)

```python
@pytest.fixture(scope="function")
def driver():
    """Provides WebDriver instance for each test"""
    driver = DriverSetup.get_driver(headless=False)
    yield driver
    DriverSetup.quit_driver(driver)

@pytest.fixture(scope="function")
def test_data():
    """Provides test data from JSON file"""
    with open("src/utils/test_data.json", "r") as f:
        data = json.load(f)
    return data

@pytest.fixture(scope="function")
def login_page(driver):
    """Provides LoginPage object"""
    return LoginPage(driver)
```

### Test Data (test_data.json)

```json
{
  "users": {
    "valid_user": {
      "email": "testuser@example.com",
      "password": "TestPassword123!",
      "name": "Test User"
    },
    "invalid_user": {
      "email": "invalid@example.com",
      "password": "WrongPassword123!"
    }
  },
  "products": {
    "product_1": {
      "name": "Laptop",
      "category": "Electronics",
      "price": 999.99
    }
  },
  "checkout": {
    "shipping_address": "123 Main Street, Springfield, IL 62701",
    "payment_method": "credit_card"
  }
}
```

## 🎭 Page Object Model

### Page Classes

- **BasePage**: Base class with common methods
- **HomePage**: Home page interactions
- **LoginPage**: Login and authentication
- **ProductsPage**: Product listing and filtering
- **CartPage**: Shopping cart operations
- **CheckoutPage**: Checkout and payment

### Example Usage

```python
def test_login_valid_credentials(self, login_page, base_url, test_data):
    # Navigate to login page
    login_page.navigate_to_login(base_url)
    
    # Get test data
    valid_user = test_data["users"]["valid_user"]
    
    # Perform login
    login_page.login(valid_user["email"], valid_user["password"])
    
    # Verify successful login
    assert login_page.is_logout_visible()
```

## ⚡ Performance Testing

### JMeter Test Plan Configuration

The test plan includes:
- **Thread Group**: 50 virtual users, 60-second ramp-up
- **HTTP Samplers**: Home, Products, Cart, Checkout pages
- **Assertions**: Response code 200, response time < 2 seconds
- **Listeners**: Results collection and reporting

### Running Performance Tests

```bash
# Run JMeter test plan
jmeter -n -t jmeter/load_test_plan.jmx -l reports/jmeter_results.jtl -e -o reports/jmeter_report/

# Run with custom thread count
jmeter -n -t jmeter/load_test_plan.jmx -l reports/jmeter_results.jtl -e -o reports/jmeter_report/ -Jthreads=100

# View results
open reports/jmeter_report/index.html
```

### Performance Metrics

- **Response Time**: Average, min, max, 90th percentile
- **Throughput**: Requests per second
- **Error Rate**: Percentage of failed requests
- **Success Rate**: Percentage of successful requests

## 🐛 Troubleshooting

### Common Issues and Solutions

#### Issue: ChromeDriver Not Found
```bash
# Solution: Reinstall webdriver-manager
pip install --upgrade webdriver-manager

# Clear cache
rm -rf ~/.wdm/
```

#### Issue: Element Not Found
```bash
# Solution: Increase wait time
# In .env file:
EXPLICIT_WAIT=20

# Or in test:
WebDriverWait(driver, 20).until(EC.presence_of_element_located(locator))
```

#### Issue: Tests Timeout
```bash
# Solution: Run with longer timeout
pytest src/tests/ --timeout=600

# Or increase in pytest.ini
timeout = 600
```

#### Issue: Port Already in Use
```bash
# Find process using port 3000
lsof -i :3000

# Kill process
kill -9 <PID>
```

#### Issue: Headless Mode Issues
```bash
# Solution: Run in non-headless mode
# In .env file:
HEADLESS=false

# Or run specific test:
HEADLESS=false pytest src/tests/test_login.py -v
```

### Debug Mode

Enable detailed logging:

```python
# In test file
import logging
logging.basicConfig(level=logging.DEBUG)

# Or run with log level
pytest src/tests/ --log-cli-level=DEBUG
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

## 📞 Support and Resources

### Documentation
- [Selenium Documentation](https://www.selenium.dev/documentation/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Allure Documentation](https://docs.qameta.io/allure/)
- [JMeter Documentation](https://jmeter.apache.org/usermanual/index.html)
- [Jenkins Documentation](https://www.jenkins.io/doc/)

### Useful Commands

```bash
# List all available tests
pytest src/tests/ --collect-only

# Run tests with specific Python version
python3.9 -m pytest src/tests/ -v

# Generate test coverage report
pytest src/tests/ --cov=src --cov-report=html

# Run tests in parallel
pytest src/tests/ -n auto

# Run tests with custom markers
pytest src/tests/ -m "smoke and ui" -v

# Generate JUnit XML report
pytest src/tests/ --junit-xml=reports/junit.xml
```

## 🎓 Next Steps

1. **Customize Test Data**: Update `test_data.json` with your application data
2. **Update Locators**: Modify page object locators for your application
3. **Add More Tests**: Extend test cases for additional functionality
4. **Configure Jenkins**: Set up CI/CD pipeline for automated execution
5. **Monitor Performance**: Track performance metrics over time

## 📝 Notes

- All tests are independent and can run in any order
- Tests use implicit and explicit waits for element synchronization
- Screenshots are captured on test failures (when using Allure)
- Test logs are stored in `logs/` directory
- Reports are generated in `reports/` directory

---

For more information, refer to the main [README.md](README.md) in the testing directory.
