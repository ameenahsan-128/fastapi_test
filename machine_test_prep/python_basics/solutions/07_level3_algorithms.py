"""
SOLUTIONS: Algorithm Problems
"""

def two_sum(nums, target):
    """Find two numbers that add up to target, return their indices"""
    # Using hash map for O(n) solution
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []


def most_frequent(lst):
    """Find the most frequent element in list"""
    if not lst:
        return None
    
    # Count frequencies
    freq = {}
    for item in lst:
        freq[item] = freq.get(item, 0) + 1
    
    # Find max
    return max(freq, key=freq.get)
    
    # Alternative using Counter:
    # from collections import Counter
    # return Counter(lst).most_common(1)[0][0]


def longest_substring(s):
    """Find length of longest substring without repeating characters"""
    char_set = set()
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        char_set.add(s[right])
        max_length = max(max_length, right - left + 1)
    
    return max_length


def merge_intervals(intervals):
    """Merge overlapping intervals"""
    if not intervals:
        return []
    
    # Sort by start time
    intervals.sort(key=lambda x: x[0])
    
    merged = [intervals[0]]
    
    for current in intervals[1:]:
        last = merged[-1]
        
        if current[0] <= last[1]:  # Overlapping
            # Merge by updating end time
            merged[-1] = [last[0], max(last[1], current[1])]
        else:
            merged.append(current)
    
    return merged


# KEY LEARNING POINTS:
# 1. Hash map pattern: store seen values with indices
# 2. enumerate() gives both index and value
# 3. Sliding window: two pointers (left, right)
# 4. Set for O(1) lookup
# 5. max(dict, key=dict.get) finds key with max value
# 6. Sort before processing intervals
# 7. Check overlap: current_start <= last_end

# ALGORITHM PATTERNS:
# 1. Two Sum: Hash map to store complements
# 2. Frequency: Dictionary counting
# 3. Sliding Window: Two pointers, expand/contract
# 4. Intervals: Sort first, then merge

# TIME COMPLEXITY:
# - two_sum: O(n) with hash map
# - most_frequent: O(n) for counting
# - longest_substring: O(n) sliding window
# - merge_intervals: O(n log n) for sorting

# COMMON MISTAKES:
# - Forgetting to handle empty input
# - Not considering edge cases
# - Using nested loops (O(n²)) when hash map works (O(n))
# - Not sorting before processing intervals
