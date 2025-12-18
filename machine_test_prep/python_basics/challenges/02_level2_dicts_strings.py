"""
🟡 LEVEL 2: Dictionary & String Manipulation (15 minutes)

CHALLENGE: Common interview patterns with dictionaries and strings

TASKS:
1. word_frequency(text) - Count word frequency in a string (case-insensitive)
2. merge_dicts(dict1, dict2) - Merge two dicts, summing values for common keys
3. group_by_length(words) - Group words by their length
4. is_anagram(str1, str2) - Check if two strings are anagrams

EXAMPLES:
word_frequency("Hello world hello") -> {"hello": 2, "world": 1}
merge_dicts({"a": 1, "b": 2}, {"b": 3, "c": 4}) -> {"a": 1, "b": 5, "c": 4}
group_by_length(["hi", "hello", "hey", "world"]) -> {2: ["hi"], 3: ["hey"], 5: ["hello", "world"]}
is_anagram("listen", "silent") -> True

⏱️ START YOUR TIMER NOW!
"""

def word_frequency(text):
    """Count frequency of each word (case-insensitive)"""
    pass  # TODO: Implement this


def merge_dicts(dict1, dict2):
    """Merge two dictionaries, summing values for common keys"""
    pass  # TODO: Implement this


def group_by_length(words):
    """Group words by their length"""
    pass  # TODO: Implement this


def is_anagram(str1, str2):
    """Check if two strings are anagrams"""
    pass  # TODO: Implement this


if __name__ == "__main__":
    print("Testing word_frequency:", word_frequency("Hello world hello"))
    print("Testing merge_dicts:", merge_dicts({"a": 1, "b": 2}, {"b": 3, "c": 4}))
    print("Testing group_by_length:", group_by_length(["hi", "hello", "hey", "world"]))
    print("Testing is_anagram:", is_anagram("listen", "silent"))
