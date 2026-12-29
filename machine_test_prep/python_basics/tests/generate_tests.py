"""
Automated test file generator for Python basics challenges
This script generates test files for challenges that don't have tests yet
"""

import os

# Test templates for each challenge
TESTS_TO_CREATE = {
    "test_03.py": {
        "challenge_file": "03_level3_oop_decorators.py",
        "module_name": "level3_oop_decorators",
        "functions": ["BankAccount", "timer", "validate_positive"],
        "tests": """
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
"""
    },
    "test_04.py": {
        "challenge_file": "04_level1_comprehensions.py",
        "module_name": "level1_comprehensions",
        "functions": ["squares", "even_numbers", "word_lengths", "flatten"],
        "tests": """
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
"""
    },
    "test_05.py": {
        "challenge_file": "05_level2_sorting.py",
        "module_name": "level2_sorting",
        "functions": ["sort_by_length", "sort_by_second", "sort_dict_by_value", "custom_sort"],
        "tests": """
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
"""
    },
    "test_06.py": {
        "challenge_file": "06_level2_nested_data.py",
        "module_name": "level2_nested_data",
        "functions": ["get_nested_value", "flatten_dict", "group_by_key", "transpose_matrix"],
        "tests": """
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
"""
    },
    "test_07.py": {
        "challenge_file": "07_level3_algorithms.py",
        "module_name": "level3_algorithms",
        "functions": ["binary_search", "fibonacci", "is_palindrome"],
        "tests": """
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
"""
    }
}

# Template for test file
TEST_TEMPLATE = '''"""
Test suite for Challenge {challenge_num}: {challenge_name}
Run with: python -m pytest python_basics/tests/{test_file} -v
"""

import importlib.util
import os

# Load the challenge module
module_path = os.path.join(os.path.dirname(__file__), '..', 'challenges', '{challenge_file}')
spec = importlib.util.spec_from_file_location("{module_name}", os.path.abspath(module_path))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

{function_imports}

{test_functions}

if __name__ == "__main__":
{test_calls}
    print("\\n🎉 All tests passed! Great job!")
'''

def generate_test_file(test_name, config):
    """Generate a single test file"""
    challenge_num = test_name.replace("test_", "").replace(".py", "")
    challenge_name = config["challenge_file"].replace(".py", "").replace("_", " ").title()
    
    # Generate function imports
    function_imports = "\n".join([f"{func} = module.{func}" for func in config["functions"]])
    
    # Get test functions
    test_functions = config["tests"].strip()
    
    # Generate test calls for main
    test_calls = "\n".join([f"    test_{func.lower()}()" for func in config["functions"]])
    
    content = TEST_TEMPLATE.format(
        challenge_num=challenge_num,
        challenge_name=challenge_name,
        test_file=test_name,
        challenge_file=config["challenge_file"],
        module_name=config["module_name"],
        function_imports=function_imports,
        test_functions=test_functions,
        test_calls=test_calls
    )
    
    return content

def main():
    """Generate all test files"""
    tests_dir = "/home/expertz/test/machine_test_prep/python_basics/tests"
    
    for test_name, config in TESTS_TO_CREATE.items():
        test_path = os.path.join(tests_dir, test_name)
        
        if os.path.exists(test_path):
            print(f"⏭️  Skipping {test_name} (already exists)")
            continue
        
        content = generate_test_file(test_name, config)
        
        with open(test_path, 'w') as f:
            f.write(content)
        
        print(f"✅ Created {test_name}")
    
    print("\n🎉 Test file generation complete!")

if __name__ == "__main__":
    main()
