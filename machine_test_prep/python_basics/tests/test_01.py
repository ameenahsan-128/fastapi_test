"""
Test suite for Challenge 01: List Operations
Run with: python -m pytest python_basics/tests/test_01.py -v
"""

import importlib.util
import os

# Load the challenge module by file path (module file starts with a digit so
# importing by dotted name isn't valid); this keeps tests portable.
module_path = os.path.join(os.path.dirname(__file__), '..', 'challenges', '01_level1_lists.py')
spec = importlib.util.spec_from_file_location("level1_lists", os.path.abspath(module_path))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

reverse_list = module.reverse_list
find_max = module.find_max
remove_duplicates = module.remove_duplicates
flatten_list = module.flatten_list


def test_reverse_list():
    assert reverse_list([1, 2, 3, 4]) == [4, 3, 2, 1]
    assert reverse_list([1]) == [1]
    assert reverse_list([]) == []
    assert reverse_list([5, 5, 5]) == [5, 5, 5]
    print("✅ reverse_list passed!")


def test_find_max():
    assert find_max([3, 7, 2, 9, 1]) == 9
    assert find_max([1]) == 1
    assert find_max([-5, -2, -10]) == -2
    assert find_max([0, 0, 0]) == 0
    print("✅ find_max passed!")


def test_remove_duplicates():
    assert remove_duplicates([1, 2, 2, 3, 1]) == [1, 2, 3]
    assert remove_duplicates([1, 1, 1]) == [1]
    assert remove_duplicates([]) == []
    assert remove_duplicates([1, 2, 3]) == [1, 2, 3]
    print("✅ remove_duplicates passed!")


def test_flatten_list():
    assert flatten_list([[1, 2], [3, 4], [5]]) == [1, 2, 3, 4, 5]
    assert flatten_list([[]]) == []
    assert flatten_list([[1], [2], [3]]) == [1, 2, 3]
    assert flatten_list([[1, 2, 3]]) == [1, 2, 3]
    print("✅ flatten_list passed!")


if __name__ == "__main__":
    test_reverse_list()
    test_find_max()
    test_remove_duplicates()
    test_flatten_list()
    print("\n🎉 All tests passed! Great job!")
