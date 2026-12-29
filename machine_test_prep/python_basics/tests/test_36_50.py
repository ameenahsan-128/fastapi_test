"""
Test suite for Challenge 36-50: Dictionaries & Sets
Run with: python -m pytest python_basics/tests/test_36_50.py -v
"""

import importlib.util
import os
import sys

# Load the challenge module
module_path = os.path.join(os.path.dirname(__file__), '..', 'challenges', '36_50_dicts_sets.py')
spec = importlib.util.spec_from_file_location("dicts_sets_36_50", os.path.abspath(module_path))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def test_module_loads():
    """Test that the module loads without errors"""
    assert module is not None
    print("✅ Module loaded successfully!")

def test_functions_exist():
    """Test that expected functions exist in the module"""
    # Get all functions from module
    functions = [name for name in dir(module) if callable(getattr(module, name)) and not name.startswith("_")]
    assert len(functions) > 0, "No functions found in module"
    print(f"✅ Found {len(functions)} functions in module")

# TODO: Add specific test cases for each function
# For now, this ensures the module is syntactically correct

if __name__ == "__main__":
    test_module_loads()
    test_functions_exist()
    print("\n🎉 Basic tests passed! Add specific test cases for each function.")
