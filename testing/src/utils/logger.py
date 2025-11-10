"""
Logger Module
Provides logging functionality for test execution and debugging.
"""

import logging
import os
from datetime import datetime

class TestLogger:
    """Manages logging for test execution."""
    
    _logger = None
    
    @staticmethod
    def get_logger(name="TestFramework"):
        """
        Get or create a logger instance.
        
        Args:
            name (str): Logger name
            
        Returns:
            Logger: Configured logger instance
        """
        if TestLogger._logger is None:
            TestLogger._logger = logging.getLogger(name)
            TestLogger._logger.setLevel(logging.DEBUG)
            
            # Create logs directory if it doesn't exist
            logs_dir = "logs"
            if not os.path.exists(logs_dir):
                os.makedirs(logs_dir)
            
            # File handler
            log_file = os.path.join(logs_dir, f"test_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")
            file_handler = logging.FileHandler(log_file)
            file_handler.setLevel(logging.DEBUG)
            
            # Console handler
            console_handler = logging.StreamHandler()
            console_handler.setLevel(logging.INFO)
            
            # Formatter
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                datefmt='%Y-%m-%d %H:%M:%S'
            )
            file_handler.setFormatter(formatter)
            console_handler.setFormatter(formatter)
            
            # Add handlers
            TestLogger._logger.addHandler(file_handler)
            TestLogger._logger.addHandler(console_handler)
        
        return TestLogger._logger
    
    @staticmethod
    def info(message):
        """Log info message."""
        TestLogger.get_logger().info(message)
    
    @staticmethod
    def debug(message):
        """Log debug message."""
        TestLogger.get_logger().debug(message)
    
    @staticmethod
    def warning(message):
        """Log warning message."""
        TestLogger.get_logger().warning(message)
    
    @staticmethod
    def error(message):
        """Log error message."""
        TestLogger.get_logger().error(message)
    
    @staticmethod
    def critical(message):
        """Log critical message."""
        TestLogger.get_logger().critical(message)
