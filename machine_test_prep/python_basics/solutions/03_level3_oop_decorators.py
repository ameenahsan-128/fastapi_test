"""
SOLUTIONS: Classes & Decorators
"""

import time
from functools import wraps


# TASK 1: BankAccount Class
class BankAccount:
    """Implement a basic bank account"""
    
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    
    def deposit(self, amount):
        """Add money to account"""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
    
    def withdraw(self, amount):
        """Remove money from account"""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount
    
    def get_balance(self):
        """Return current balance"""
        return self.balance
    
    def __str__(self):
        """String representation"""
        return f"Account of {self.owner}: ${self.balance}"


# TASK 2: Timer Decorator
def timer(func):
    """Decorator that prints execution time"""
    @wraps(func)  # Preserves function metadata
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} took {end_time - start_time:.2f} seconds")
        return result
    return wrapper


# TASK 3: Validate Positive Decorator
def validate_positive(func):
    """Decorator that ensures all numeric arguments are positive"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Check positional arguments
        for arg in args:
            if isinstance(arg, (int, float)) and arg < 0:
                raise ValueError(f"All arguments must be positive, got {arg}")
        
        # Check keyword arguments
        for key, value in kwargs.items():
            if isinstance(value, (int, float)) and value < 0:
                raise ValueError(f"All arguments must be positive, got {key}={value}")
        
        return func(*args, **kwargs)
    return wrapper


# KEY LEARNING POINTS:
# 1. __init__ is the constructor
# 2. self refers to the instance
# 3. __str__ for string representation
# 4. Decorators are functions that wrap other functions
# 5. @wraps preserves original function metadata
# 6. *args and **kwargs for flexible arguments
# 7. Input validation is important (check edge cases)
# 8. Raise exceptions for invalid inputs


# COMMON MISTAKES TO AVOID:
# 1. Forgetting 'self' in method definitions
# 2. Not using @wraps in decorators
# 3. Not returning the result in decorator wrapper
# 4. Forgetting to return the wrapper function
# 5. Not handling edge cases (negative amounts, insufficient balance)
