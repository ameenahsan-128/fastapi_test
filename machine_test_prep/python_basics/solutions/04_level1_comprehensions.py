"""
SOLUTIONS: List Comprehensions & Filtering
"""

def squares(n):
    """Return list of squares from 1 to n using list comprehension"""
    return [i**2 for i in range(1, n+1)]


def evens(lst):
    """Return only even numbers using list comprehension"""
    return [x for x in lst if x % 2 == 0]


def uppercase_words(text):
    """Return list of uppercase words from sentence"""
    return [word for word in text.split() if word.isupper()]


def flatten_and_filter(nested_lst, threshold):
    """Flatten nested list and keep only values > threshold"""
    return [item for sublist in nested_lst for item in sublist if item > threshold]


# KEY LEARNING POINTS:
# 1. List comprehension syntax: [expression for item in iterable if condition]
# 2. range(1, n+1) includes n
# 3. x % 2 == 0 checks for even numbers
# 4. str.isupper() checks if string is all uppercase
# 5. Nested comprehension: [item for sublist in nested for item in sublist]
# 6. Can combine flattening with filtering in one comprehension

# COMMON PATTERNS:
# - Transformation: [x*2 for x in lst]
# - Filtering: [x for x in lst if x > 0]
# - Both: [x*2 for x in lst if x > 0]
# - Nested: [item for sublist in nested for item in sublist]
