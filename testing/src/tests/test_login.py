"""
Login Tests
Test cases for user authentication and login functionality.
"""

import pytest
import allure
from src.utils.logger import TestLogger


@allure.feature("Authentication")
@allure.story("User Login")
class TestLogin:
    """Test cases for login functionality."""
    
    logger = TestLogger.get_logger()
    
    @allure.title("Test login with valid credentials")
    @allure.description("Verify user can login with valid email and password")
    @pytest.mark.smoke
    @pytest.mark.ui
    def test_login_valid_credentials(self, login_page, base_url, test_data):
        """Test login with valid credentials."""
        self.logger.info("Test: Login with valid credentials")
        
        login_page.navigate_to_login(base_url)
        
        valid_user = test_data["users"]["valid_user"]
        login_page.login(valid_user["email"], valid_user["password"])
        
        # Wait for redirect to home page
        import time
        time.sleep(2)
        
        # Verify successful login by checking if logout button is visible
        assert login_page.is_logout_visible(), "Logout button not visible after login"
        self.logger.info("Test passed: User logged in successfully")
    
    @allure.title("Test login with invalid credentials")
    @allure.description("Verify login fails with invalid email and password")
    @pytest.mark.smoke
    @pytest.mark.ui
    def test_login_invalid_credentials(self, login_page, base_url, test_data):
        """Test login with invalid credentials."""
        self.logger.info("Test: Login with invalid credentials")
        
        login_page.navigate_to_login(base_url)
        
        invalid_user = test_data["users"]["invalid_user"]
        login_page.login(invalid_user["email"], invalid_user["password"])
        
        # Verify error message is displayed
        assert login_page.is_error_message_visible(), "Error message not displayed"
        self.logger.info("Test passed: Error message displayed for invalid credentials")
    
    @allure.title("Test login page elements")
    @allure.description("Verify all login page elements are present")
    @pytest.mark.sanity
    @pytest.mark.ui
    def test_login_page_elements(self, login_page, base_url):
        """Test login page has all required elements."""
        self.logger.info("Test: Login page elements")
        
        login_page.navigate_to_login(base_url)
        
        # Verify page elements are visible
        assert login_page.is_element_visible(login_page.EMAIL_INPUT), "Email input not visible"
        assert login_page.is_element_visible(login_page.PASSWORD_INPUT), "Password input not visible"
        assert login_page.is_element_visible(login_page.LOGIN_BUTTON), "Login button not visible"
        
        self.logger.info("Test passed: All login page elements are visible")
    
    @allure.title("Test forgot password link")
    @allure.description("Verify forgot password link navigates to correct page")
    @pytest.mark.regression
    @pytest.mark.ui
    def test_forgot_password_link(self, login_page, base_url):
        """Test forgot password link."""
        self.logger.info("Test: Forgot password link")
        
        login_page.navigate_to_login(base_url)
        login_page.click_forgot_password_link()
        
        # Verify navigation to forgot password page
        import time
        time.sleep(1)
        assert "forgot" in login_page.driver.current_url.lower(), "Not navigated to forgot password page"
        
        self.logger.info("Test passed: Forgot password link works correctly")
    
    @allure.title("Test sign up link")
    @allure.description("Verify sign up link navigates to registration page")
    @pytest.mark.regression
    @pytest.mark.ui
    def test_signup_link(self, login_page, base_url):
        """Test sign up link."""
        self.logger.info("Test: Sign up link")
        
        login_page.navigate_to_login(base_url)
        login_page.click_signup_link()
        
        # Verify navigation to signup page
        import time
        time.sleep(1)
        assert "signup" in login_page.driver.current_url.lower() or "register" in login_page.driver.current_url.lower(), "Not navigated to signup page"
        
        self.logger.info("Test passed: Sign up link works correctly")
    
    @allure.title("Test remember me checkbox")
    @allure.description("Verify remember me checkbox can be checked")
    @pytest.mark.regression
    @pytest.mark.ui
    def test_remember_me_checkbox(self, login_page, base_url):
        """Test remember me checkbox."""
        self.logger.info("Test: Remember me checkbox")
        
        login_page.navigate_to_login(base_url)
        login_page.check_remember_me()
        
        # Verify checkbox is checked
        checkbox = login_page.find_element(login_page.REMEMBER_ME)
        assert checkbox.is_selected(), "Remember me checkbox not checked"
        
        self.logger.info("Test passed: Remember me checkbox works correctly")
    
    @allure.title("Test empty email field")
    @allure.description("Verify login fails when email field is empty")
    @pytest.mark.regression
    @pytest.mark.ui
    def test_login_empty_email(self, login_page, base_url, test_data):
        """Test login with empty email."""
        self.logger.info("Test: Login with empty email")
        
        login_page.navigate_to_login(base_url)
        
        valid_user = test_data["users"]["valid_user"]
        login_page.enter_password(valid_user["password"])
        login_page.click_login_button()
        
        # Verify error message or validation
        import time
        time.sleep(1)
        # Check if still on login page
        assert "login" in login_page.driver.current_url.lower(), "Should remain on login page"
        
        self.logger.info("Test passed: Login with empty email failed as expected")
    
    @allure.title("Test empty password field")
    @allure.description("Verify login fails when password field is empty")
    @pytest.mark.regression
    @pytest.mark.ui
    def test_login_empty_password(self, login_page, base_url, test_data):
        """Test login with empty password."""
        self.logger.info("Test: Login with empty password")
        
        login_page.navigate_to_login(base_url)
        
        valid_user = test_data["users"]["valid_user"]
        login_page.enter_email(valid_user["email"])
        login_page.click_login_button()
        
        # Verify error message or validation
        import time
        time.sleep(1)
        # Check if still on login page
        assert "login" in login_page.driver.current_url.lower(), "Should remain on login page"
        
        self.logger.info("Test passed: Login with empty password failed as expected")
