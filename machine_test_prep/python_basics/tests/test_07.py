"""
Test suite for Challenge 07: 07 Level3 Algorithms
Run with: python -m pytest python_basics/tests/test_07.py -v
"""

import importlib.util
import os

# Load the challenge module
module_path = os.path.join(os.path.dirname(__file__), '..', 'challenges', '07_level3_algorithms.py')
spec = importlib.util.spec_from_file_location("level3_algorithms", os.path.abspath(module_path))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

binary_search = module.binary_search
fibonacci = module.fibonacci
is_palindrome = module.is_palindrome

def test_binary_search():
    assert binary_search([1, 2, 3, 4, 5], 3) == 2
    assert binary_search([1, 2, 3, 4, 5], 6) == -1
    print("✅ binary_search passed!")

def test_fibonacci():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(5) == 5
    assert fibonacci(10) == 55
    print("✅ fibonacci passed!")

def test_is_palindrome():
    assert is_palindrome("racecar") == True
    assert is_palindrome("hello") == False
    assert is_palindrome("A man a plan a canal Panama") == True
    print("✅ is_palindrome passed!")

if __name__ == "__main__":
    test_binary_search()
    test_fibonacci()
    test_is_palindrome()
    print("\n🎉 All tests passed! Great job!")
