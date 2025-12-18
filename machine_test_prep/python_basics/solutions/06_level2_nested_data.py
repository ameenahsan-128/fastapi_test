"""
SOLUTIONS: Nested Data Structures
"""

def get_nested_value(data, keys):
    """Safely get value from nested dictionary using list of keys"""
    result = data
    for key in keys:
        if isinstance(result, dict) and key in result:
            result = result[key]
        else:
            return None
    return result


def flatten_dict(nested_dict, parent_key='', sep='.'):
    """Flatten nested dictionary with dot notation"""
    items = []
    for key, value in nested_dict.items():
        new_key = f"{parent_key}{sep}{key}" if parent_key else key
        if isinstance(value, dict):
            items.extend(flatten_dict(value, new_key, sep=sep).items())
        else:
            items.append((new_key, value))
    return dict(items)


def group_by_key(list_of_dicts, key):
    """Group list of dictionaries by key value"""
    result = {}
    for item in list_of_dicts:
        group_key = item.get(key)
        if group_key not in result:
            result[group_key] = []
        result[group_key].append(item)
    return result
    
    # Alternative using defaultdict:
    # from collections import defaultdict
    # result = defaultdict(list)
    # for item in list_of_dicts:
    #     result[item[key]].append(item)
    # return dict(result)


def transform_nested(data):
    """Transform nested structure: calculate average of scores"""
    result = []
    for student in data:
        avg = sum(student['scores']) / len(student['scores'])
        result.append({
            'name': student['name'],
            'average': avg
        })
    return result
    
    # List comprehension alternative:
    # return [{'name': s['name'], 'average': sum(s['scores'])/len(s['scores'])} 
    #         for s in data]


# KEY LEARNING POINTS:
# 1. Safely access nested dicts: check isinstance and 'in'
# 2. Recursion for flattening nested structures
# 3. f-strings for building keys: f"{parent}{sep}{key}"
# 4. defaultdict simplifies grouping
# 5. .get() for safe dict access
# 6. List comprehension for transforming data
# 7. sum() and len() for averages

# COMMON PATTERNS:
# - Safe access: data.get('key', default)
# - Check type: isinstance(value, dict)
# - Recursion for nested structures
# - Grouping: use defaultdict or manual dict building
# - Transformation: list comprehension or loop

# NESTED DATA TIPS:
# - Always validate data exists before accessing
# - Use .get() instead of [] for optional keys
# - Consider edge cases (empty lists, None values)
# - Recursion is powerful for unknown depth
