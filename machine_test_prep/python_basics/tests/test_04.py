"""
Test suite for Challenge 04: 04 Level1 Comprehensions
Run with: python -m pytest python_basics/tests/test_04.py -v
"""

import importlib.util
import os

# Load the challenge module
module_path = os.path.join(os.path.dirname(__file__), '..', 'challenges', '04_level1_comprehensions.py')
spec = importlib.util.spec_from_file_location("level1_comprehensions", os.path.abspath(module_path))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

squares = module.squares
even_numbers = module.even_numbers
word_lengths = module.word_lengths
flatten = module.flatten

def test_squares():
    assert squares([1, 2, 3, 4]) == [1, 4, 9, 16]
    assert squares([]) == []
    assert squares([5]) == [25]
    print("✅ squares passed!")

def test_even_numbers():
    assert even_numbers([1, 2, 3, 4, 5, 6]) == [2, 4, 6]
    assert even_numbers([1, 3, 5]) == []
    assert even_numbers([]) == []
    print("✅ even_numbers passed!")

def test_word_lengths():
    assert word_lengths(["hi", "hello", "hey"]) == [2, 5, 3]
    assert word_lengths([]) == []
    print("✅ word_lengths passed!")

def test_flatten():
    assert flatten([[1, 2], [3, 4]]) == [1, 2, 3, 4]
    assert flatten([[]]) == []
    print("✅ flatten passed!")

if __name__ == "__main__":
    test_squares()
    test_even_numbers()
    test_word_lengths()
    test_flatten()
    print("\n🎉 All tests passed! Great job!")
