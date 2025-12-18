"""
🔴 LEVEL 3: Classes & Decorators (20 minutes)

CHALLENGE: Object-oriented programming and decorators - common in machine tests!

TASKS:
1. Create a BankAccount class with:
   - __init__(owner, balance=0)
   - deposit(amount) - add money
   - withdraw(amount) - remove money (check sufficient balance)
   - get_balance() - return current balance
   - __str__() - return "Account of {owner}: ${balance}"

2. Create a decorator @timer that prints execution time of a function

3. Create a decorator @validate_positive that ensures all numeric arguments are positive

EXAMPLE:
acc = BankAccount("John", 100)
acc.deposit(50)  # balance = 150
acc.withdraw(30)  # balance = 120
print(acc)  # "Account of John: $120"

@timer
def slow_function():
    time.sleep(1)
# Should print: "slow_function took 1.00 seconds"

@validate_positive
def add(a, b):
    return a + b
add(5, 3)  # Returns 8
add(-5, 3)  # Raises ValueError

⏱️ START YOUR TIMER NOW!
"""

import time
from functools import wraps

# TASK 1: BankAccount Class
class BankAccount:
    """Implement a basic bank account"""
    pass  # TODO: Implement this


# TASK 2: Timer Decorator
def timer(func):
    """Decorator that prints execution time"""
    pass  # TODO: Implement this


# TASK 3: Validate Positive Decorator
def validate_positive(func):
    """Decorator that ensures all numeric arguments are positive"""
    pass  # TODO: Implement this


if __name__ == "__main__":
    # Test BankAccount
    print("=== Testing BankAccount ===")
    acc = BankAccount("John", 100)
    acc.deposit(50)
    print(f"After deposit: {acc.get_balance()}")
    acc.withdraw(30)
    print(f"After withdrawal: {acc.get_balance()}")
    print(acc)
    
    # Test timer decorator
    print("\n=== Testing @timer ===")
    @timer
    def slow_function():
        time.sleep(0.5)
    slow_function()
    
    # Test validate_positive decorator
    print("\n=== Testing @validate_positive ===")
    @validate_positive
    def add(a, b):
        return a + b
    
    print(f"add(5, 3) = {add(5, 3)}")
    try:
        print(f"add(-5, 3) = {add(-5, 3)}")
    except ValueError as e:
        print(f"Caught error: {e}")
