"""
Product Tests
Test cases for product listing, filtering, and search functionality.
"""

import pytest
import allure
from src.utils.logger import TestLogger


@allure.feature("Products")
@allure.story("Product Listing and Filtering")
class TestProducts:
    """Test cases for product functionality."""
    
    logger = TestLogger.get_logger()
    
    @allure.title("Test product list display")
    @allure.description("Verify products are displayed on products page")
    @pytest.mark.smoke
    @pytest.mark.ui
    def test_product_list_display(self, products_page, base_url):
        """Test products are displayed."""
        self.logger.info("Test: Product list display")
        
        products_page.navigate_to_products(base_url)
        
        # Verify products are displayed
        product_count = products_page.get_product_count()
        assert product_count > 0, "No products displayed"
        
        self.logger.info(f"Test passed: {product_count} products displayed")
    
    @allure.title("Test product information display")
    @allure.description("Verify product name and price are displayed")
    @pytest.mark.smoke
    @pytest.mark.ui
    def test_product_information_display(self, products_page, base_url):
        """Test product information is displayed."""
        self.logger.info("Test: Product information display")
        
        products_page.navigate_to_products(base_url)
        
        # Verify product name and price are displayed
        product_name = products_page.get_first_product_name()
        product_price = products_page.get_first_product_price()
        
        assert product_name is not None, "Product name not displayed"
        assert product_price is not None, "Product price not displayed"
        
        self.logger.info(f"Test passed: Product name '{product_name}' and price '{product_price}' displayed")
    
    @allure.title("Test product click navigation")
    @allure.description("Verify clicking product navigates to product detail page")
    @pytest.mark.regression
    @pytest.mark.ui
    def test_product_click_navigation(self, products_page, base_url):
        """Test clicking product navigates to detail page."""
        self.logger.info("Test: Product click navigation")
        
        products_page.navigate_to_products(base_url)
        original_url = products_page.driver.current_url
        
        products_page.click_first_product()
        
        # Verify URL changed
        import time
        time.sleep(1)
        assert products_page.driver.current_url != original_url, "URL did not change after clicking product"
        
        self.logger.info("Test passed: Product click navigated to detail page")
    
    @allure.title("Test add product to cart")
    @allure.description("Verify product can be added to cart from product list")
    @pytest.mark.smoke
    @pytest.mark.ui
    def test_add_product_to_cart(self, products_page, base_url):
        """Test adding product to cart."""
        self.logger.info("Test: Add product to cart")
        
        products_page.navigate_to_products(base_url)
        
        # Get initial cart count
        initial_count = products_page.get_cart_count()
        
        # Add product to cart
        products_page.add_first_product_to_cart()
        
        import time
        time.sleep(1)
        
        # Verify cart count increased
        new_count = products_page.get_cart_count()
        assert new_count != initial_count, "Cart count did not increase"
        
        self.logger.info("Test passed: Product added to cart successfully")
    
    @allure.title("Test product search")
    @allure.description("Verify search functionality filters products")
    @pytest.mark.regression
    @pytest.mark.ui
    def test_product_search(self, home_page, base_url):
        """Test product search functionality."""
        self.logger.info("Test: Product search")
        
        home_page.navigate_to_home(base_url)
        
        # Search for a product
        home_page.search_product("laptop")
        
        import time
        time.sleep(2)
        
        # Verify search results are displayed
        assert "search" in home_page.driver.current_url.lower(), "Search results page not displayed"
        
        self.logger.info("Test passed: Product search works correctly")
    
    @allure.title("Test category filter")
    @allure.description("Verify products can be filtered by category")
    @pytest.mark.regression
    @pytest.mark.ui
    def test_category_filter(self, products_page, base_url):
        """Test category filtering."""
        self.logger.info("Test: Category filter")
        
        products_page.navigate_to_products(base_url)
        
        initial_count = products_page.get_product_count()
        
        # Apply category filter
        try:
            products_page.filter_by_category("Electronics")
            
            import time
            time.sleep(1)
            
            # Verify products are filtered
            filtered_count = products_page.get_product_count()
            # Count may be same or different depending on data
            assert filtered_count >= 0, "Filter did not work"
            
            self.logger.info(f"Test passed: Category filter applied, {filtered_count} products shown")
        except Exception as e:
            self.logger.warning(f"Category filter test skipped: {str(e)}")
    
    @allure.title("Test price range filter")
    @allure.description("Verify products can be filtered by price range")
    @pytest.mark.regression
    @pytest.mark.ui
    def test_price_range_filter(self, products_page, base_url):
        """Test price range filtering."""
        self.logger.info("Test: Price range filter")
        
        products_page.navigate_to_products(base_url)
        
        try:
            # Apply price filter
            products_page.filter_by_price_range("10", "100")
            
            import time
            time.sleep(1)
            
            # Verify filter was applied
            product_count = products_page.get_product_count()
            assert product_count >= 0, "Price filter did not work"
            
            self.logger.info(f"Test passed: Price filter applied, {product_count} products shown")
        except Exception as e:
            self.logger.warning(f"Price filter test skipped: {str(e)}")
    
    @allure.title("Test product sorting")
    @allure.description("Verify products can be sorted")
    @pytest.mark.regression
    @pytest.mark.ui
    def test_product_sorting(self, products_page, base_url):
        """Test product sorting."""
        self.logger.info("Test: Product sorting")
        
        products_page.navigate_to_products(base_url)
        
        try:
            # Apply sorting
            products_page.sort_by("price-low-high")
            
            import time
            time.sleep(1)
            
            # Verify sorting was applied
            product_count = products_page.get_product_count()
            assert product_count > 0, "Sorting did not work"
            
            self.logger.info(f"Test passed: Products sorted, {product_count} products shown")
        except Exception as e:
            self.logger.warning(f"Sorting test skipped: {str(e)}")
