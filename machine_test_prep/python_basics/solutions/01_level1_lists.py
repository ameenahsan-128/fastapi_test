"""
SOLUTIONS: List Operations

Study these solutions ONLY after attempting the challenge yourself!
"""

def reverse_list(lst):
    """Reverse a list without using .reverse() or [::-1]"""
    result = []
    for i in range(len(lst) - 1, -1, -1):
        result.append(lst[i])
    return result
    
    # Alternative approach using two pointers:
    # result = lst.copy()
    # left, right = 0, len(result) - 1
    # while left < right:
    #     result[left], result[right] = result[right], result[left]
    #     left += 1
    #     right -= 1
    # return result


def find_max(lst):
    """Find maximum number without using max()"""
    if not lst:
        return None
    
    max_val = lst[0]
    for num in lst[1:]:
        if num > max_val:
            max_val = num
    return max_val


def remove_duplicates(lst):
    """Remove duplicates while maintaining order"""
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result
    
    # One-liner alternative (but less readable):
    # return list(dict.fromkeys(lst))


def flatten_list(nested_lst):
    """Flatten a nested list one level deep"""
    result = []
    for sublist in nested_lst:
        for item in sublist:
            result.append(item)
    return result
    
    # List comprehension alternative:
    # return [item for sublist in nested_lst for item in sublist]


# KEY LEARNING POINTS:
# 1. Manual iteration is often needed in interviews
# 2. Set for tracking seen items (O(1) lookup)
# 3. Multiple approaches exist - know at least 2
# 4. Edge cases: empty lists, single elements
