"""
Checkout Page Object
Contains locators and methods for checkout page interactions.
"""

from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage

class CheckoutPage(BasePage):
    """Checkout page object model."""
    
    # Locators
    SHIPPING_ADDRESS_INPUT = (By.ID, "shipping-address")
    CITY_INPUT = (By.ID, "city")
    STATE_INPUT = (By.ID, "state")
    ZIP_INPUT = (By.ID, "zip-code")
    COUNTRY_INPUT = (By.ID, "country")
    PHONE_INPUT = (By.ID, "phone")
    EMAIL_INPUT = (By.ID, "email")
    PAYMENT_METHOD = (By.NAME, "payment-method")
    CREDIT_CARD_OPTION = (By.ID, "credit-card")
    PAYPAL_OPTION = (By.ID, "paypal")
    CARD_NUMBER_INPUT = (By.ID, "card-number")
    CARD_EXPIRY_INPUT = (By.ID, "card-expiry")
    CARD_CVV_INPUT = (By.ID, "card-cvv")
    CARDHOLDER_NAME_INPUT = (By.ID, "cardholder-name")
    ORDER_SUMMARY = (By.ID, "order-summary")
    ORDER_TOTAL = (By.ID, "order-total")
    PLACE_ORDER_BTN = (By.ID, "place-order-btn")
    CANCEL_BTN = (By.ID, "cancel-btn")
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message")
    SUCCESS_MESSAGE = (By.CLASS_NAME, "success-message")
    ORDER_NUMBER = (By.ID, "order-number")
    
    def __init__(self, driver):
        """Initialize checkout page."""
        super().__init__(driver)
        self.logger.info("Initializing CheckoutPage")
    
    def navigate_to_checkout(self, base_url):
        """Navigate to checkout page."""
        self.driver.get(f"{base_url}/checkout")
        self.logger.info(f"Navigated to checkout page: {base_url}/checkout")
    
    def enter_shipping_address(self, address):
        """
        Enter shipping address.
        
        Args:
            address (str): Street address
        """
        self.send_keys(self.SHIPPING_ADDRESS_INPUT, address)
        self.logger.info(f"Entered shipping address: {address}")
    
    def enter_city(self, city):
        """
        Enter city.
        
        Args:
            city (str): City name
        """
        self.send_keys(self.CITY_INPUT, city)
        self.logger.info(f"Entered city: {city}")
    
    def enter_state(self, state):
        """
        Enter state.
        
        Args:
            state (str): State name
        """
        self.send_keys(self.STATE_INPUT, state)
        self.logger.info(f"Entered state: {state}")
    
    def enter_zip_code(self, zip_code):
        """
        Enter zip code.
        
        Args:
            zip_code (str): Zip code
        """
        self.send_keys(self.ZIP_INPUT, zip_code)
        self.logger.info(f"Entered zip code: {zip_code}")
    
    def enter_country(self, country):
        """
        Enter country.
        
        Args:
            country (str): Country name
        """
        self.send_keys(self.COUNTRY_INPUT, country)
        self.logger.info(f"Entered country: {country}")
    
    def enter_phone(self, phone):
        """
        Enter phone number.
        
        Args:
            phone (str): Phone number
        """
        self.send_keys(self.PHONE_INPUT, phone)
        self.logger.info(f"Entered phone: {phone}")
    
    def enter_email(self, email):
        """
        Enter email address.
        
        Args:
            email (str): Email address
        """
        self.send_keys(self.EMAIL_INPUT, email)
        self.logger.info(f"Entered email: {email}")
    
    def select_credit_card_payment(self):
        """Select credit card as payment method."""
        self.click_element(self.CREDIT_CARD_OPTION)
        self.logger.info("Selected credit card payment")
    
    def select_paypal_payment(self):
        """Select PayPal as payment method."""
        self.click_element(self.PAYPAL_OPTION)
        self.logger.info("Selected PayPal payment")
    
    def enter_card_number(self, card_number):
        """
        Enter card number.
        
        Args:
            card_number (str): Credit card number
        """
        self.send_keys(self.CARD_NUMBER_INPUT, card_number)
        self.logger.info("Entered card number")
    
    def enter_card_expiry(self, expiry):
        """
        Enter card expiry date.
        
        Args:
            expiry (str): Expiry date (MM/YY)
        """
        self.send_keys(self.CARD_EXPIRY_INPUT, expiry)
        self.logger.info("Entered card expiry")
    
    def enter_card_cvv(self, cvv):
        """
        Enter card CVV.
        
        Args:
            cvv (str): CVV number
        """
        self.send_keys(self.CARD_CVV_INPUT, cvv)
        self.logger.info("Entered card CVV")
    
    def enter_cardholder_name(self, name):
        """
        Enter cardholder name.
        
        Args:
            name (str): Cardholder name
        """
        self.send_keys(self.CARDHOLDER_NAME_INPUT, name)
        self.logger.info(f"Entered cardholder name: {name}")
    
    def get_order_total(self):
        """
        Get order total.
        
        Returns:
            str: Order total
        """
        total = self.get_text(self.ORDER_TOTAL)
        self.logger.info(f"Order total: {total}")
        return total
    
    def click_place_order_button(self):
        """Click place order button."""
        self.click_element(self.PLACE_ORDER_BTN)
        self.logger.info("Clicked place order button")
    
    def click_cancel_button(self):
        """Click cancel button."""
        self.click_element(self.CANCEL_BTN)
        self.logger.info("Clicked cancel button")
    
    def get_error_message(self):
        """
        Get error message.
        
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
            bool: True if visible
        """
        return self.is_element_visible(self.ERROR_MESSAGE)
    
    def get_success_message(self):
        """
        Get success message.
        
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
            bool: True if visible
        """
        return self.is_element_visible(self.SUCCESS_MESSAGE)
    
    def get_order_number(self):
        """
        Get order number from confirmation.
        
        Returns:
            str: Order number
        """
        order_num = self.get_text(self.ORDER_NUMBER)
        self.logger.info(f"Order number: {order_num}")
        return order_num
