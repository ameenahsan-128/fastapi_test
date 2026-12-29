"""
Test suite for Challenge 05: 05 Level2 Sorting
Run with: python -m pytest python_basics/tests/test_05.py -v
"""

import importlib.util
import os

# Load the challenge module
module_path = os.path.join(os.path.dirname(__file__), '..', 'challenges', '05_level2_sorting.py')
spec = importlib.util.spec_from_file_location("level2_sorting", os.path.abspath(module_path))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

sort_by_length = module.sort_by_length
sort_by_second = module.sort_by_second
sort_dict_by_value = module.sort_dict_by_value
custom_sort = module.custom_sort

def test_sort_by_length():
    assert sort_by_length(["hi", "hello", "hey"]) == ["hi", "hey", "hello"]
    assert sort_by_length([]) == []
    print("✅ sort_by_length passed!")

def test_sort_by_second():
    assert sort_by_second([(1, 3), (2, 1), (3, 2)]) == [(2, 1), (3, 2), (1, 3)]
    print("✅ sort_by_second passed!")

def test_sort_dict_by_value():
    result = sort_dict_by_value({"a": 3, "b": 1, "c": 2})
    assert list(result.items()) == [("b", 1), ("c", 2), ("a", 3)]
    print("✅ sort_dict_by_value passed!")

def test_custom_sort():
    assert custom_sort([1, 2, 3, 4, 5]) == [1, 3, 5, 2, 4]
    print("✅ custom_sort passed!")

if __name__ == "__main__":
    test_sort_by_length()
    test_sort_by_second()
    test_sort_dict_by_value()
    test_custom_sort()
    print("\n🎉 All tests passed! Great job!")
