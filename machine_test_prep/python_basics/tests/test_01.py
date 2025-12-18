"""
Test suite for Challenge 01: List Operations
Run with: python -m pytest python_basics/tests/test_01.py -v
"""

import sys
sys.path.insert(0, '../challenges')

from challenges.01_level1_lists import reverse_list, find_max, remove_duplicates, flatten_list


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
