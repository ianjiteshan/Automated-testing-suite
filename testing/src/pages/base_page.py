"""
Base Page Object Model
Provides common functionality for all page objects.
"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from src.utils.logger import TestLogger
import time

class BasePage:
    """Base class for all page objects."""
    
    def __init__(self, driver):
        """
        Initialize the page object.
        
        Args:
            driver (WebDriver): Selenium WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.logger = TestLogger.get_logger()
    
    def find_element(self, locator):
        """
        Find an element using the provided locator.
        
        Args:
            locator (tuple): Locator tuple (By, value)
            
        Returns:
            WebElement: Found element
        """
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            self.logger.debug(f"Element found: {locator}")
            return element
        except Exception as e:
            self.logger.error(f"Failed to find element: {locator} - {str(e)}")
            raise
    
    def find_elements(self, locator):
        """
        Find multiple elements using the provided locator.
        
        Args:
            locator (tuple): Locator tuple (By, value)
            
        Returns:
            list: List of found elements
        """
        try:
            elements = self.driver.find_elements(*locator)
            self.logger.debug(f"Found {len(elements)} elements: {locator}")
            return elements
        except Exception as e:
            self.logger.error(f"Failed to find elements: {locator} - {str(e)}")
            raise
    
    def click_element(self, locator):
        """
        Click an element.
        
        Args:
            locator (tuple): Locator tuple (By, value)
        """
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
            self.logger.debug(f"Clicked element: {locator}")
        except Exception as e:
            self.logger.error(f"Failed to click element: {locator} - {str(e)}")
            raise
    
    def send_keys(self, locator, text):
        """
        Send keys to an element.
        
        Args:
            locator (tuple): Locator tuple (By, value)
            text (str): Text to send
        """
        try:
            element = self.find_element(locator)
            element.clear()
            element.send_keys(text)
            self.logger.debug(f"Sent keys to element: {locator}")
        except Exception as e:
            self.logger.error(f"Failed to send keys: {locator} - {str(e)}")
            raise
    
    def get_text(self, locator):
        """
        Get text from an element.
        
        Args:
            locator (tuple): Locator tuple (By, value)
            
        Returns:
            str: Element text
        """
        try:
            element = self.find_element(locator)
            text = element.text
            self.logger.debug(f"Got text from element: {locator} - {text}")
            return text
        except Exception as e:
            self.logger.error(f"Failed to get text: {locator} - {str(e)}")
            raise
    
    def is_element_visible(self, locator):
        """
        Check if an element is visible.
        
        Args:
            locator (tuple): Locator tuple (By, value)
            
        Returns:
            bool: True if visible, False otherwise
        """
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            self.logger.debug(f"Element is visible: {locator}")
            return True
        except:
            self.logger.debug(f"Element is not visible: {locator}")
            return False
    
    def wait_for_url_change(self, original_url, timeout=10):
        """
        Wait for URL to change from the original URL.
        
        Args:
            original_url (str): Original URL
            timeout (int): Timeout in seconds
        """
        try:
            self.wait.until(lambda driver: driver.current_url != original_url)
            self.logger.debug(f"URL changed from {original_url}")
        except Exception as e:
            self.logger.error(f"URL did not change - {str(e)}")
            raise
    
    def take_screenshot(self, filename):
        """
        Take a screenshot of the current page.
        
        Args:
            filename (str): Filename for the screenshot
        """
        try:
            self.driver.save_screenshot(filename)
            self.logger.debug(f"Screenshot saved: {filename}")
        except Exception as e:
            self.logger.error(f"Failed to take screenshot: {str(e)}")
