"""
Home Page Object
Contains locators and methods for home page interactions.
"""

from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage

class HomePage(BasePage):
    """Home page object model."""
    
    # Locators
    LOGO = (By.XPATH, "//img[@alt='Logo']")
    NAV_PRODUCTS = (By.LINK_TEXT, "Products")
    NAV_CART = (By.LINK_TEXT, "Cart")
    NAV_ACCOUNT = (By.LINK_TEXT, "Account")
    NAV_LOGIN = (By.LINK_TEXT, "Login")
    NAV_LOGOUT = (By.LINK_TEXT, "Logout")
    SEARCH_BOX = (By.ID, "search-input")
    SEARCH_BUTTON = (By.ID, "search-button")
    FEATURED_PRODUCTS = (By.CLASS_NAME, "featured-product")
    CATEGORY_FILTER = (By.CLASS_NAME, "category-filter")
    PRICE_FILTER = (By.CLASS_NAME, "price-filter")
    PRODUCT_CARD = (By.CLASS_NAME, "product-card")
    ADD_TO_CART_BUTTON = (By.CLASS_NAME, "add-to-cart-btn")
    CART_COUNT = (By.ID, "cart-count")
    
    def __init__(self, driver):
        """Initialize home page."""
        super().__init__(driver)
        self.logger.info("Initializing HomePage")
    
    def navigate_to_home(self, base_url):
        """Navigate to home page."""
        self.driver.get(base_url)
        self.logger.info(f"Navigated to home page: {base_url}")
    
    def click_products_nav(self):
        """Click on Products navigation link."""
        self.click_element(self.NAV_PRODUCTS)
        self.logger.info("Clicked Products navigation")
    
    def click_cart_nav(self):
        """Click on Cart navigation link."""
        self.click_element(self.NAV_CART)
        self.logger.info("Clicked Cart navigation")
    
    def click_account_nav(self):
        """Click on Account navigation link."""
        self.click_element(self.NAV_ACCOUNT)
        self.logger.info("Clicked Account navigation")
    
    def click_login_nav(self):
        """Click on Login navigation link."""
        self.click_element(self.NAV_LOGIN)
        self.logger.info("Clicked Login navigation")
    
    def click_logout_nav(self):
        """Click on Logout navigation link."""
        self.click_element(self.NAV_LOGOUT)
        self.logger.info("Clicked Logout navigation")
    
    def search_product(self, search_term):
        """
        Search for a product.
        
        Args:
            search_term (str): Product name to search
        """
        self.send_keys(self.SEARCH_BOX, search_term)
        self.click_element(self.SEARCH_BUTTON)
        self.logger.info(f"Searched for product: {search_term}")
    
    def get_featured_products_count(self):
        """
        Get count of featured products.
        
        Returns:
            int: Number of featured products
        """
        products = self.find_elements(self.FEATURED_PRODUCTS)
        count = len(products)
        self.logger.info(f"Found {count} featured products")
        return count
    
    def get_cart_count(self):
        """
        Get current cart item count.
        
        Returns:
            str: Cart count
        """
        count = self.get_text(self.CART_COUNT)
        self.logger.info(f"Cart count: {count}")
        return count
    
    def is_login_visible(self):
        """
        Check if login link is visible.
        
        Returns:
            bool: True if login is visible
        """
        return self.is_element_visible(self.NAV_LOGIN)
    
    def is_logout_visible(self):
        """
        Check if logout link is visible.
        
        Returns:
            bool: True if logout is visible
        """
        return self.is_element_visible(self.NAV_LOGOUT)
