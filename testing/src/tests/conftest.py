"""
Pytest Configuration and Fixtures
Provides common fixtures for test setup and teardown.
"""

import pytest
import json
from src.utils.driver_setup import DriverSetup
from src.utils.logger import TestLogger
from src.pages.home_page import HomePage
from src.pages.login_page import LoginPage
from src.pages.products_page import ProductsPage
from src.pages.cart_page import CartPage
from src.pages.checkout_page import CheckoutPage


@pytest.fixture(scope="function")
def driver():
    """
    Fixture to provide WebDriver instance for each test.
    Automatically quits driver after test completion.
    """
    logger = TestLogger.get_logger()
    logger.info("Setting up WebDriver")
    
    driver = DriverSetup.get_driver(headless=False)
    
    yield driver
    
    logger.info("Tearing down WebDriver")
    DriverSetup.quit_driver(driver)


@pytest.fixture(scope="function")
def base_url():
    """Fixture to provide base URL."""
    return DriverSetup.get_base_url()


@pytest.fixture(scope="function")
def test_data():
    """Fixture to provide test data from JSON file."""
    with open("src/utils/test_data.json", "r") as f:
        data = json.load(f)
    return data


@pytest.fixture(scope="function")
def home_page(driver):
    """Fixture to provide HomePage object."""
    return HomePage(driver)


@pytest.fixture(scope="function")
def login_page(driver):
    """Fixture to provide LoginPage object."""
    return LoginPage(driver)


@pytest.fixture(scope="function")
def products_page(driver):
    """Fixture to provide ProductsPage object."""
    return ProductsPage(driver)


@pytest.fixture(scope="function")
def cart_page(driver):
    """Fixture to provide CartPage object."""
    return CartPage(driver)


@pytest.fixture(scope="function")
def checkout_page(driver):
    """Fixture to provide CheckoutPage object."""
    return CheckoutPage(driver)


@pytest.fixture(scope="session", autouse=True)
def setup_logging():
    """Setup logging for all tests."""
    logger = TestLogger.get_logger()
    logger.info("=" * 80)
    logger.info("Starting Test Execution")
    logger.info("=" * 80)
    
    yield
    
    logger.info("=" * 80)
    logger.info("Test Execution Completed")
    logger.info("=" * 80)
