"""
Test suite for Challenge 02: Dictionary & String Manipulation
Run with: python -m pytest python_basics/tests/test_02.py -v
"""

import importlib.util
import os

# Load the challenge module
module_path = os.path.join(os.path.dirname(__file__), '..', 'challenges', '02_level2_dicts_strings.py')
spec = importlib.util.spec_from_file_location("level2_dicts_strings", os.path.abspath(module_path))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

word_frequency = module.word_frequency
merge_dicts = module.merge_dicts
group_by_length = module.group_by_length
is_anagram = module.is_anagram


def test_word_frequency():
    assert word_frequency("Hello world hello") == {"hello": 2, "world": 1}
    assert word_frequency("test") == {"test": 1}
    assert word_frequency("a a a b b c") == {"a": 3, "b": 2, "c": 1}
    assert word_frequency("") == {}
    print("✅ word_frequency passed!")


def test_merge_dicts():
    assert merge_dicts({"a": 1, "b": 2}, {"b": 3, "c": 4}) == {"a": 1, "b": 5, "c": 4}
    assert merge_dicts({}, {"a": 1}) == {"a": 1}
    assert merge_dicts({"a": 1}, {}) == {"a": 1}
    assert merge_dicts({"x": 10}, {"x": 5}) == {"x": 15}
    print("✅ merge_dicts passed!")


def test_group_by_length():
    result = group_by_length(["hi", "hello", "hey", "world"])
    assert result == {2: ["hi"], 3: ["hey"], 5: ["hello", "world"]}
    assert group_by_length([]) == {}
    assert group_by_length(["a", "bb", "ccc"]) == {1: ["a"], 2: ["bb"], 3: ["ccc"]}
    print("✅ group_by_length passed!")


def test_is_anagram():
    assert is_anagram("listen", "silent") == True
    assert is_anagram("hello", "world") == False
    assert is_anagram("a", "a") == True
    assert is_anagram("abc", "bca") == True
    assert is_anagram("test", "best") == False
    print("✅ is_anagram passed!")


if __name__ == "__main__":
    test_word_frequency()
    test_merge_dicts()
    test_group_by_length()
    test_is_anagram()
    print("\n🎉 All tests passed! Great job!")
