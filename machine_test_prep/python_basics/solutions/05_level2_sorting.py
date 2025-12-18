"""
SOLUTIONS: Sorting & Lambda Functions
"""

def sort_by_length(words):
    """Sort list of strings by length"""
    return sorted(words, key=len)
    # Alternative: words.sort(key=len); return words


def sort_by_second(tuples_list):
    """Sort list of tuples by second element"""
    return sorted(tuples_list, key=lambda x: x[1])


def top_n_students(students, n):
    """Return top n students by score (highest first)"""
    return sorted(students, key=lambda s: s['score'], reverse=True)[:n]


def custom_sort(lst):
    """Sort: evens first (ascending), then odds (descending)"""
    evens = sorted([x for x in lst if x % 2 == 0])
    odds = sorted([x for x in lst if x % 2 != 0], reverse=True)
    return evens + odds
    
    # Alternative using key function:
    # return sorted(lst, key=lambda x: (x % 2, x if x % 2 == 0 else -x))


# KEY LEARNING POINTS:
# 1. sorted() returns new list, .sort() modifies in place
# 2. key parameter takes a function
# 3. lambda x: x[1] - anonymous function to get second element
# 4. reverse=True for descending order
# 5. Can chain: sorted(...)[: n] to get top n
# 6. Dictionary access in lambda: lambda s: s['score']
# 7. Complex sorting: separate, sort, combine

# COMMON SORTING PATTERNS:
# - By length: sorted(lst, key=len)
# - By attribute: sorted(lst, key=lambda x: x.attr)
# - By dict value: sorted(lst, key=lambda x: x['key'])
# - Reverse: sorted(lst, reverse=True)
# - Multiple criteria: sorted(lst, key=lambda x: (x.a, x.b))

# LAMBDA SYNTAX:
# lambda arguments: expression
# lambda x: x * 2
# lambda x, y: x + y
# lambda x: x['name']
