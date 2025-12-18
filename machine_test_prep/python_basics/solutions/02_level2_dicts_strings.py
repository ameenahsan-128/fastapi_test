"""
SOLUTIONS: Dictionary & String Manipulation
"""

def word_frequency(text):
    """Count frequency of each word (case-insensitive)"""
    words = text.lower().split()
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq
    
    # Alternative using Counter:
    # from collections import Counter
    # return dict(Counter(text.lower().split()))


def merge_dicts(dict1, dict2):
    """Merge two dictionaries, summing values for common keys"""
    result = dict1.copy()
    for key, value in dict2.items():
        result[key] = result.get(key, 0) + value
    return result
    
    # Python 3.9+ alternative:
    # from collections import Counter
    # return dict(Counter(dict1) + Counter(dict2))


def group_by_length(words):
    """Group words by their length"""
    groups = {}
    for word in words:
        length = len(word)
        if length not in groups:
            groups[length] = []
        groups[length].append(word)
    return groups
    
    # Alternative using defaultdict:
    # from collections import defaultdict
    # groups = defaultdict(list)
    # for word in words:
    #     groups[len(word)].append(word)
    # return dict(groups)


def is_anagram(str1, str2):
    """Check if two strings are anagrams"""
    # Remove spaces and convert to lowercase
    s1 = str1.replace(" ", "").lower()
    s2 = str2.replace(" ", "").lower()
    
    # Check if lengths are different
    if len(s1) != len(s2):
        return False
    
    # Count characters
    char_count = {}
    for char in s1:
        char_count[char] = char_count.get(char, 0) + 1
    
    for char in s2:
        if char not in char_count:
            return False
        char_count[char] -= 1
        if char_count[char] < 0:
            return False
    
    return True
    
    # Simpler alternative:
    # return sorted(s1) == sorted(s2)


# KEY LEARNING POINTS:
# 1. dict.get(key, default) is safer than dict[key]
# 2. defaultdict can simplify grouping operations
# 3. Counter is powerful for frequency counting
# 4. String manipulation: .lower(), .split(), .replace()
# 5. Anagram check: sorting vs character counting (time/space tradeoff)
