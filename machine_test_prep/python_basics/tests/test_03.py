"""
Test suite for Challenge 03: 03 Level3 Oop Decorators
Run with: python -m pytest python_basics/tests/test_03.py -v
"""

import importlib.util
import os

# Load the challenge module
module_path = os.path.join(os.path.dirname(__file__), '..', 'challenges', '03_level3_oop_decorators.py')
spec = importlib.util.spec_from_file_location("level3_oop_decorators", os.path.abspath(module_path))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

BankAccount = module.BankAccount
timer = module.timer
validate_positive = module.validate_positive

def test_bank_account():
    account = BankAccount("John", 100)
    assert account.get_balance() == 100
    account.deposit(50)
    assert account.get_balance() == 150
    account.withdraw(30)
    assert account.get_balance() == 120
    print("✅ BankAccount passed!")

def test_timer():
    import time
    @timer
    def slow_function():
        time.sleep(0.1)
        return "done"
    result = slow_function()
    assert result == "done"
    print("✅ timer passed!")

def test_validate_positive():
    @validate_positive
    def add(a, b):
        return a + b
    assert add(5, 3) == 8
    try:
        add(-1, 5)
        assert False, "Should have raised ValueError"
    except ValueError:
        pass
    print("✅ validate_positive passed!")

if __name__ == "__main__":
    test_bankaccount()
    test_timer()
    test_validate_positive()
    print("\n🎉 All tests passed! Great job!")
