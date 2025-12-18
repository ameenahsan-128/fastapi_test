"""
🟡 LEVEL 2: Nested Data Structures (15 minutes)

CHALLENGE: Working with nested dicts/lists - VERY common in APIs!

TASKS:
1. get_nested_value(data, keys) - Safely get nested dict value
   data = {"a": {"b": {"c": 10}}}, keys = ["a", "b", "c"] -> 10
   
2. flatten_dict(nested_dict) - Flatten nested dictionary
   {"a": {"b": 1, "c": 2}} -> {"a.b": 1, "a.c": 2}
   
3. group_by_key(list_of_dicts, key) - Group list of dicts by key value
   [{"type": "A", "val": 1}, {"type": "A", "val": 2}] -> {"A": [{"type": "A", "val": 1}, ...]}
   
4. transform_nested(data) - Transform nested structure
   [{"name": "John", "scores": [80, 90]}] -> [{"name": "John", "average": 85}]

⏱️ START YOUR TIMER NOW!
"""

def get_nested_value(data, keys):
    """Safely get value from nested dictionary using list of keys"""
    pass  # TODO: Implement this


def flatten_dict(nested_dict, parent_key='', sep='.'):
    """Flatten nested dictionary with dot notation"""
    pass  # TODO: Implement this


def group_by_key(list_of_dicts, key):
    """Group list of dictionaries by key value"""
    pass  # TODO: Implement this


def transform_nested(data):
    """Transform nested structure: calculate average of scores"""
    pass  # TODO: Implement this


if __name__ == "__main__":
    # Test 1
    data = {"a": {"b": {"c": 10}}}
    print("Testing get_nested_value:", get_nested_value(data, ["a", "b", "c"]))
    
    # Test 2
    nested = {"a": {"b": 1, "c": 2}, "d": 3}
    print("Testing flatten_dict:", flatten_dict(nested))
    
    # Test 3
    items = [
        {"type": "A", "value": 1},
        {"type": "B", "value": 2},
        {"type": "A", "value": 3}
    ]
    print("Testing group_by_key:", group_by_key(items, "type"))
    
    # Test 4
    students = [
        {"name": "John", "scores": [80, 90, 85]},
        {"name": "Jane", "scores": [90, 95, 92]}
    ]
    print("Testing transform_nested:", transform_nested(students))
