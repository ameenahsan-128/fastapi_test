"""
Solutions: Advanced Python Topics
"""

import re
import json
import csv
from functools import reduce

# NOTE: These are basic implementations. Study and understand them!

def validate_email_regex(email):
    """Validate email using regex"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_phone_regex(phone):
    """Validate phone number using regex"""
    # Matches formats: 123-456-7890, (123) 456-7890, 123.456.7890, 1234567890
    pattern = r'^(\d{3}[-.\s]??\d{3}[-.\s]??\d{4}|\(\d{3}\)\s*\d{3}[-.\s]??\d{4})$'
    return bool(re.match(pattern, phone))


def read_file_lines(filename):
    """Read file and return lines as list"""
    try:
        with open(filename, 'r') as f:
            return [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return []


def write_file_data(filename, data):
    """Write data to file"""
    with open(filename, 'w') as f:
        if isinstance(data, list):
            f.write('\n'.join(str(item) for item in data))
        else:
            f.write(str(data))
    return True


def parse_json_file(filename):
    """Parse JSON file and return dict"""
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def read_csv_to_dict(filename):
    """Read CSV and return list of dicts"""
    try:
        with open(filename, 'r') as f:
            reader = csv.DictReader(f)
            return list(reader)
    except FileNotFoundError:
        return []


def try_except_example(value):
    """Exception handling example"""
    try:
        result = 10 / value
        return result
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except TypeError:
        return "Invalid type"
    except Exception as e:
        return f"Error: {str(e)}"


def custom_exception():
    """Create custom exception class"""
    class CustomError(Exception):
        def __init__(self, message):
            self.message = message
            super().__init__(self.message)
    
    return CustomError


def list_vs_generator_memory(n):
    """Compare memory usage - returns generator"""
    # Generator uses less memory
    return (x**2 for x in range(n))


def map_example(numbers):
    """Use map to transform list"""
    return list(map(lambda x: x * 2, numbers))


def filter_example(numbers):
    """Use filter to filter list"""
    return list(filter(lambda x: x % 2 == 0, numbers))


def reduce_example(numbers):
    """Use reduce to aggregate"""
    return reduce(lambda x, y: x + y, numbers, 0)


def zip_example(list1, list2):
    """Use zip to combine iterables"""
    return list(zip(list1, list2))


def enumerate_example(items):
    """Use enumerate in loop"""
    return [(i, item) for i, item in enumerate(items)]


def any_all_example(numbers):
    """Use any() and all()"""
    has_positive = any(x > 0 for x in numbers)
    all_positive = all(x > 0 for x in numbers)
    return {"any_positive": has_positive, "all_positive": all_positive}
