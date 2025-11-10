"""
Driver Setup Module
Handles WebDriver initialization and configuration for Selenium tests.
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os
from dotenv import load_dotenv

load_dotenv()

class DriverSetup:
    """Manages WebDriver initialization and configuration."""
    
    @staticmethod
    def get_driver(headless=False):
        """
        Initialize and return a Chrome WebDriver instance.
        
        Args:
            headless (bool): Run browser in headless mode if True
            
        Returns:
            WebDriver: Configured Chrome WebDriver instance
        """
        chrome_options = Options()
        
        # Add common options
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-plugins")
        chrome_options.add_argument("--disable-images")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        
        if headless:
            chrome_options.add_argument("--headless=new")
            chrome_options.add_argument("--window-size=1920,1080")
        
        # Initialize driver with webdriver-manager
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Set implicit wait
        driver.implicitly_wait(10)
        
        return driver
    
    @staticmethod
    def quit_driver(driver):
        """
        Safely quit the WebDriver instance.
        
        Args:
            driver (WebDriver): WebDriver instance to quit
        """
        if driver:
            driver.quit()
    
    @staticmethod
    def get_base_url():
        """
        Get the base URL for the application under test.
        
        Returns:
            str: Base URL from environment or default
        """
        return os.getenv("BASE_URL", "http://localhost:3000")
