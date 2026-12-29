"""
Batch test generator for challenges 08-110
Creates test files for all batch challenges
"""

import os

# Simple test template for batch challenges
BATCH_TEST_TEMPLATE = '''"""
Test suite for Challenge {challenge_range}: {challenge_name}
Run with: python -m pytest python_basics/tests/{test_file} -v
"""

import importlib.util
import os
import sys

# Load the challenge module
module_path = os.path.join(os.path.dirname(__file__), '..', 'challenges', '{challenge_file}')
spec = importlib.util.spec_from_file_location("{module_name}", os.path.abspath(module_path))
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
    print(f"✅ Found {{len(functions)}} functions in module")

# TODO: Add specific test cases for each function
# For now, this ensures the module is syntactically correct

if __name__ == "__main__":
    test_module_loads()
    test_functions_exist()
    print("\\n🎉 Basic tests passed! Add specific test cases for each function.")
'''

BATCH_TESTS = {
    "test_08_20.py": {
        "challenge_file": "08_20_strings.py",
        "module_name": "strings_08_20",
        "challenge_range": "08-20",
        "challenge_name": "String Operations"
    },
    "test_21_35.py": {
        "challenge_file": "21_35_lists.py",
        "module_name": "lists_21_35",
        "challenge_range": "21-35",
        "challenge_name": "List Operations"
    },
    "test_36_50.py": {
        "challenge_file": "36_50_dicts_sets.py",
        "module_name": "dicts_sets_36_50",
        "challenge_range": "36-50",
        "challenge_name": "Dictionaries & Sets"
    },
    "test_51_65.py": {
        "challenge_file": "51_65_functions.py",
        "module_name": "functions_51_65",
        "challenge_range": "51-65",
        "challenge_name": "Functions"
    },
    "test_66_80.py": {
        "challenge_file": "66_80_oop.py",
        "module_name": "oop_66_80",
        "challenge_range": "66-80",
        "challenge_name": "Object-Oriented Programming"
    },
    "test_81_95.py": {
        "challenge_file": "81_95_algorithms.py",
        "module_name": "algorithms_81_95",
        "challenge_range": "81-95",
        "challenge_name": "Algorithms"
    },
    "test_96_110.py": {
        "challenge_file": "96_110_advanced.py",
        "module_name": "advanced_96_110",
        "challenge_range": "96-110",
        "challenge_name": "Advanced Topics"
    }
}

def main():
    tests_dir = "/home/expertz/test/machine_test_prep/python_basics/tests"
    
    for test_name, config in BATCH_TESTS.items():
        test_path = os.path.join(tests_dir, test_name)
        
        if os.path.exists(test_path):
            print(f"⏭️  Skipping {test_name} (already exists)")
            continue
        
        content = BATCH_TEST_TEMPLATE.format(**config, test_file=test_name)
        
        with open(test_path, 'w') as f:
            f.write(content)
        
        print(f"✅ Created {test_name}")
    
    print("\n🎉 Batch test file generation complete!")
    print("\n📝 Note: These are basic tests. Add specific test cases for each function as needed.")

if __name__ == "__main__":
    main()
