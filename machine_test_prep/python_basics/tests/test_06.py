"""
Test suite for Challenge 06: 06 Level2 Nested Data
Run with: python -m pytest python_basics/tests/test_06.py -v
"""

import importlib.util
import os

# Load the challenge module
module_path = os.path.join(os.path.dirname(__file__), '..', 'challenges', '06_level2_nested_data.py')
spec = importlib.util.spec_from_file_location("level2_nested_data", os.path.abspath(module_path))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

get_nested_value = module.get_nested_value
flatten_dict = module.flatten_dict
group_by_key = module.group_by_key
transpose_matrix = module.transpose_matrix

def test_get_nested_value():
    data = {"a": {"b": {"c": 42}}}
    assert get_nested_value(data, ["a", "b", "c"]) == 42
    assert get_nested_value(data, ["a", "b"]) == {"c": 42}
    print("✅ get_nested_value passed!")

def test_flatten_dict():
    nested = {"a": {"b": 1, "c": 2}, "d": 3}
    result = flatten_dict(nested)
    assert "a.b" in result and result["a.b"] == 1
    print("✅ flatten_dict passed!")

def test_group_by_key():
    data = [{"type": "a", "val": 1}, {"type": "b", "val": 2}, {"type": "a", "val": 3}]
    result = group_by_key(data, "type")
    assert len(result["a"]) == 2
    print("✅ group_by_key passed!")

def test_transpose_matrix():
    matrix = [[1, 2, 3], [4, 5, 6]]
    result = transpose_matrix(matrix)
    assert result == [[1, 4], [2, 5], [3, 6]]
    print("✅ transpose_matrix passed!")

if __name__ == "__main__":
    test_get_nested_value()
    test_flatten_dict()
    test_group_by_key()
    test_transpose_matrix()
    print("\n🎉 All tests passed! Great job!")
