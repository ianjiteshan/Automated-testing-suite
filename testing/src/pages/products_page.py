"""
Products Page Object
Contains locators and methods for products page interactions.
"""

from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage

class ProductsPage(BasePage):
    """Products page object model."""
    
    # Locators
    PRODUCT_LIST = (By.CLASS_NAME, "product-list")
    PRODUCT_ITEM = (By.CLASS_NAME, "product-item")
    PRODUCT_NAME = (By.CLASS_NAME, "product-name")
    PRODUCT_PRICE = (By.CLASS_NAME, "product-price")
    PRODUCT_RATING = (By.CLASS_NAME, "product-rating")
    PRODUCT_IMAGE = (By.CLASS_NAME, "product-image")
    ADD_TO_CART_BTN = (By.CLASS_NAME, "add-to-cart-btn")
    CATEGORY_FILTER = (By.ID, "category-filter")
    PRICE_MIN_INPUT = (By.ID, "price-min")
    PRICE_MAX_INPUT = (By.ID, "price-max")
    APPLY_FILTER_BTN = (By.ID, "apply-filter-btn")
    SORT_DROPDOWN = (By.ID, "sort-dropdown")
    PRODUCT_COUNT = (By.ID, "product-count")
    NO_PRODUCTS_MESSAGE = (By.CLASS_NAME, "no-products-message")
    
    def __init__(self, driver):
        """Initialize products page."""
        super().__init__(driver)
        self.logger.info("Initializing ProductsPage")
    
    def navigate_to_products(self, base_url):
        """Navigate to products page."""
        self.driver.get(f"{base_url}/products")
        self.logger.info(f"Navigated to products page: {base_url}/products")
    
    def get_product_count(self):
        """
        Get count of products displayed.
        
        Returns:
            int: Number of products
        """
        products = self.find_elements(self.PRODUCT_ITEM)
        count = len(products)
        self.logger.info(f"Found {count} products")
        return count
    
    def get_first_product_name(self):
        """
        Get name of first product.
        
        Returns:
            str: Product name
        """
        products = self.find_elements(self.PRODUCT_ITEM)
        if products:
            name = products[0].find_element(*self.PRODUCT_NAME).text
            self.logger.info(f"First product name: {name}")
            return name
        return None
    
    def get_first_product_price(self):
        """
        Get price of first product.
        
        Returns:
            str: Product price
        """
        products = self.find_elements(self.PRODUCT_ITEM)
        if products:
            price = products[0].find_element(*self.PRODUCT_PRICE).text
            self.logger.info(f"First product price: {price}")
            return price
        return None
    
    def click_first_product(self):
        """Click on first product."""
        products = self.find_elements(self.PRODUCT_ITEM)
        if products:
            products[0].click()
            self.logger.info("Clicked first product")
    
    def add_first_product_to_cart(self):
        """Add first product to cart."""
        products = self.find_elements(self.PRODUCT_ITEM)
        if products:
            add_btn = products[0].find_element(*self.ADD_TO_CART_BTN)
            add_btn.click()
            self.logger.info("Added first product to cart")
    
    def filter_by_category(self, category):
        """
        Filter products by category.
        
        Args:
            category (str): Category name
        """
        self.click_element(self.CATEGORY_FILTER)
        category_option = (By.XPATH, f"//option[text()='{category}']")
        self.click_element(category_option)
        self.logger.info(f"Filtered by category: {category}")
    
    def filter_by_price_range(self, min_price, max_price):
        """
        Filter products by price range.
        
        Args:
            min_price (str): Minimum price
            max_price (str): Maximum price
        """
        self.send_keys(self.PRICE_MIN_INPUT, min_price)
        self.send_keys(self.PRICE_MAX_INPUT, max_price)
        self.click_element(self.APPLY_FILTER_BTN)
        self.logger.info(f"Filtered by price range: {min_price} - {max_price}")
    
    def sort_by(self, sort_option):
        """
        Sort products.
        
        Args:
            sort_option (str): Sort option (e.g., 'price-low-high')
        """
        self.click_element(self.SORT_DROPDOWN)
        option = (By.XPATH, f"//option[@value='{sort_option}']")
        self.click_element(option)
        self.logger.info(f"Sorted by: {sort_option}")
    
    def is_no_products_message_visible(self):
        """
        Check if no products message is visible.
        
        Returns:
            bool: True if message is visible
        """
        return self.is_element_visible(self.NO_PRODUCTS_MESSAGE)
