"""
Login Page Object
Contains locators and methods for login page interactions.
"""

from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage

class LoginPage(BasePage):
    """Login page object model."""
    
    # Locators
    LOGIN_HEADING = (By.TAG_NAME, "h1")
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    SIGNUP_LINK = (By.LINK_TEXT, "Sign Up")
    FORGOT_PASSWORD_LINK = (By.LINK_TEXT, "Forgot Password?")
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message")
    SUCCESS_MESSAGE = (By.CLASS_NAME, "success-message")
    REMEMBER_ME = (By.ID, "remember-me")
    
    def __init__(self, driver):
        """Initialize login page."""
        super().__init__(driver)
        self.logger.info("Initializing LoginPage")
    
    def navigate_to_login(self, base_url):
        """Navigate to login page."""
        self.driver.get(f"{base_url}/login")
        self.logger.info(f"Navigated to login page: {base_url}/login")
    
    def enter_email(self, email):
        """
        Enter email address.
        
        Args:
            email (str): Email address
        """
        self.send_keys(self.EMAIL_INPUT, email)
        self.logger.info(f"Entered email: {email}")
    
    def enter_password(self, password):
        """
        Enter password.
        
        Args:
            password (str): Password
        """
        self.send_keys(self.PASSWORD_INPUT, password)
        self.logger.info("Entered password")
    
    def click_login_button(self):
        """Click login button."""
        self.click_element(self.LOGIN_BUTTON)
        self.logger.info("Clicked login button")
    
    def login(self, email, password):
        """
        Perform login with email and password.
        
        Args:
            email (str): Email address
            password (str): Password
        """
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()
        self.logger.info(f"Logged in with email: {email}")
    
    def click_signup_link(self):
        """Click sign up link."""
        self.click_element(self.SIGNUP_LINK)
        self.logger.info("Clicked sign up link")
    
    def click_forgot_password_link(self):
        """Click forgot password link."""
        self.click_element(self.FORGOT_PASSWORD_LINK)
        self.logger.info("Clicked forgot password link")
    
    def get_error_message(self):
        """
        Get error message text.
        
        Returns:
            str: Error message
        """
        message = self.get_text(self.ERROR_MESSAGE)
        self.logger.info(f"Error message: {message}")
        return message
    
    def is_error_message_visible(self):
        """
        Check if error message is visible.
        
        Returns:
            bool: True if error message is visible
        """
        return self.is_element_visible(self.ERROR_MESSAGE)
    
    def get_success_message(self):
        """
        Get success message text.
        
        Returns:
            str: Success message
        """
        message = self.get_text(self.SUCCESS_MESSAGE)
        self.logger.info(f"Success message: {message}")
        return message
    
    def is_success_message_visible(self):
        """
        Check if success message is visible.
        
        Returns:
            bool: True if success message is visible
        """
        return self.is_element_visible(self.SUCCESS_MESSAGE)
    
    def check_remember_me(self):
        """Check remember me checkbox."""
        self.click_element(self.REMEMBER_ME)
        self.logger.info("Checked remember me")
