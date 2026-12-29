"""
🟢 LEVEL 1: List Operations (10 minutes)

CHALLENGE: Write functions to manipulate lists WITHOUT using built-in methods like .reverse(), .sort(), etc.
You must implement the logic yourself.

TASKS:
1. reverse_list(lst) - Reverse a list manually
2. find_max(lst) - Find maximum number without max()
3. remove_duplicates(lst) - Remove duplicates maintaining order
4. flatten_list(nested_lst) - Flatten a nested list one level

EXAMPLE:
reverse_list([1, 2, 3, 4]) -> [4, 3, 2, 1]
find_max([3, 7, 2, 9, 1]) -> 9
remove_duplicates([1, 2, 2, 3, 1]) -> [1, 2, 3]
flatten_list([[1, 2], [3, 4], [5]]) -> [1, 2, 3, 4, 5]

⏱️ START YOUR TIMER NOW!
"""

# Write your code below this line
# ================================

def reverse_list(lst):
    """Reverse a list without using .reverse() or [::-1]"""
    reversed_list = []
    for i in range (len(lst)):
        reversed_list.append(lst[-(i+1)])
    return reversed_list

def find_max(lst):
    """Find maximum number without using max()"""
    if not lst:
        return None

    max_val = lst[0]
    for i in lst[1:]:
        if i > max_val:
            max_val = i
    return max_val

def remove_duplicates(lst):
    """Remove duplicates while maintaining original order"""
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def flatten_list(nested_lst):
    """Flatten a nested list one level deep"""
    flat_list = []
    for i in nested_lst:
        for k in i:
            flat_list.append(k)
    return flat_list



# ================================
# Don't modify below this line (for testing)

if __name__ == "__main__":
    # Quick self-test
    print("Testing reverse_list:", reverse_list([1, 2, 3, 4]))
    print("Testing find_max:", find_max([3, 7, 2, 9, 1]))
    print("Testing remove_duplicates:", remove_duplicates([1, 2, 2, 3, 1]))
    print("Testing flatten_list:", flatten_list([[1, 2], [3, 4], [5]]))
