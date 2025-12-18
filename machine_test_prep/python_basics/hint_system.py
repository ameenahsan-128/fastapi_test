#!/usr/bin/env python3
"""
Progressive Hint System - Learn Without Spoilers

Get hints when you're stuck, but never full solutions.
Encourages 15-20 min struggle before first hint.

Usage:
  python hint_system.py <challenge_file> <function_name>
  
Example:
  python hint_system.py 01_level1_lists.py reverse_list
"""

import sys
import json
from pathlib import Path
from datetime import datetime

# Configuration
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / ".practice_data"
PROGRESS_FILE = DATA_DIR / "progress.json"

# Hint database (3 levels per common problem)
HINTS = {
    # Lists
    "reverse_list": [
        "💡 Level 1: Think about Python's slicing syntax. Can you use [::-1]?",
        "💡 Level 2: Alternative: Use a loop with two pointers (start and end) and swap elements.",
        "💡 Level 3: Structure: for i in range(len(lst)//2): swap lst[i] with lst[-(i+1)]"
    ],
    "find_max": [
        "💡 Level 1: You can use Python's built-in max() function, or iterate through the list.",
        "💡 Level 2: If iterating: keep track of the largest number seen so far.",
        "💡 Level 3: max_val = lst[0]; for num in lst: if num > max_val: max_val = num"
    ],
    "sum_list": [
        "💡 Level 1: Use Python's built-in sum() function, or accumulate in a loop.",
        "💡 Level 2: Initialize total = 0, then add each element: total += num",
        "💡 Level 3: return sum(lst) or use: total = 0; for num in lst: total += num"
    ],
    
    # Strings
    "is_palindrome": [
        "💡 Level 1: A palindrome reads the same forwards and backwards. Compare string with its reverse.",
        "💡 Level 2: Use slicing: s == s[::-1] or use two pointers from both ends.",
        "💡 Level 3: return s.lower() == s.lower()[::-1] (handle case sensitivity)"
    ],
    "count_vowels": [
        "💡 Level 1: Define vowels = 'aeiouAEIOU', then count how many characters are in this set.",
        "💡 Level 2: Use a loop: count = 0; for char in s: if char in vowels: count += 1",
        "💡 Level 3: return sum(1 for char in s if char.lower() in 'aeiou')"
    ],
    
    # Dictionaries
    "dict_invert": [
        "💡 Level 1: Create a new dict where keys become values and values become keys.",
        "💡 Level 2: Use dict comprehension: {v: k for k, v in d.items()}",
        "💡 Level 3: return {value: key for key, value in original_dict.items()}"
    ],
    "merge_dicts": [
        "💡 Level 1: Python 3.9+ has the | operator. Or use {**dict1, **dict2}",
        "💡 Level 2: Create new dict, update with first, then second: result = dict1.copy(); result.update(dict2)",
        "💡 Level 3: return {**dict1, **dict2} or dict1 | dict2 (Python 3.9+)"
    ],
    
    # Algorithms
    "bubble_sort": [
        "💡 Level 1: Compare adjacent elements and swap if they're in wrong order. Repeat until sorted.",
        "💡 Level 2: Use nested loops: outer loop for passes, inner loop for comparisons.",
        "💡 Level 3: for i in range(len(arr)): for j in range(len(arr)-i-1): if arr[j] > arr[j+1]: swap"
    ],
    "binary_search": [
        "💡 Level 1: Only works on sorted arrays. Compare middle element, then search left or right half.",
        "💡 Level 2: Use two pointers: left=0, right=len(arr)-1. Calculate mid = (left+right)//2",
        "💡 Level 3: while left <= right: mid = (left+right)//2; if arr[mid] == target: return mid"
    ],
    "fibonacci": [
        "💡 Level 1: Fibonacci: each number is sum of previous two. Start with 0, 1.",
        "💡 Level 2: Use iteration with two variables: a, b = 0, 1; then a, b = b, a+b",
        "💡 Level 3: result = [0, 1]; for i in range(2, n): result.append(result[-1] + result[-2])"
    ],
    
    # OOP
    "Stack": [
        "💡 Level 1: Stack is LIFO (Last In First Out). Use a list internally.",
        "💡 Level 2: push() uses append(), pop() uses pop(), peek() returns last element.",
        "💡 Level 3: class Stack: def __init__(self): self.items = []; def push(self, item): self.items.append(item)"
    ],
    "Queue": [
        "💡 Level 1: Queue is FIFO (First In First Out). Use a list or collections.deque.",
        "💡 Level 2: enqueue() adds to end, dequeue() removes from front.",
        "💡 Level 3: Use collections.deque for O(1) operations: from collections import deque"
    ],
    
    # Recursion
    "factorial": [
        "💡 Level 1: Factorial: n! = n * (n-1) * ... * 1. Base case: 0! = 1",
        "💡 Level 2: Recursive: factorial(n) = n * factorial(n-1) if n > 0 else 1",
        "💡 Level 3: def factorial(n): return 1 if n <= 1 else n * factorial(n-1)"
    ],
    
    # Default hint for unknown problems
    "default": [
        "💡 Level 1: Break the problem into smaller steps. What's the first thing you need to do?",
        "💡 Level 2: Think about edge cases. What if the input is empty? What if it's very large?",
        "💡 Level 3: Try writing pseudocode first. Don't worry about syntax, focus on logic."
    ]
}


def load_progress():
    """Load progress data"""
    if not PROGRESS_FILE.exists():
        return {"hint_usage": {}}
    
    with open(PROGRESS_FILE, 'r') as f:
        return json.load(f)


def save_progress(data):
    """Save progress data"""
    DATA_DIR.mkdir(exist_ok=True)
    with open(PROGRESS_FILE, 'w') as f:
        json.dump(data, f, indent=2)


def track_hint_usage(challenge, function_name, level):
    """Track which hints were used"""
    progress = load_progress()
    
    if "hint_usage" not in progress:
        progress["hint_usage"] = {}
    
    key = f"{challenge}::{function_name}"
    
    if key not in progress["hint_usage"]:
        progress["hint_usage"][key] = {
            "first_hint_time": datetime.now().isoformat(),
            "levels_used": []
        }
    
    if level not in progress["hint_usage"][key]["levels_used"]:
        progress["hint_usage"][key]["levels_used"].append(level)
    
    save_progress(progress)


def show_hint(challenge_file, function_name):
    """Show progressive hints for a function"""
    print("\n" + "="*60)
    print("💡 PROGRESSIVE HINT SYSTEM")
    print("="*60 + "\n")
    
    print(f"Challenge: {challenge_file}")
    print(f"Function: {function_name}\n")
    
    # Get hints for this function
    hints = HINTS.get(function_name, HINTS["default"])
    
    # Check if already used hints
    progress = load_progress()
    key = f"{challenge_file}::{function_name}"
    used_levels = []
    
    if "hint_usage" in progress and key in progress["hint_usage"]:
        used_levels = progress["hint_usage"][key]["levels_used"]
    
    # Reminder about struggle time
    if not used_levels:
        print("⚠️  REMINDER: Have you struggled for 15-20 minutes?")
        print("   Learning happens during the struggle, not from hints!\n")
        
        response = input("Continue to hints? (y/n): ").strip().lower()
        if response != 'y':
            print("\n💪 Great! Keep trying on your own first.\n")
            return
    
    print("\n" + "-"*60)
    
    # Show hints progressively
    for i, hint in enumerate(hints, 1):
        if i in used_levels:
            print(f"\n{hint} [USED]")
        else:
            print(f"\n{hint}")
            track_hint_usage(challenge_file, function_name, i)
            
            if i < len(hints):
                print("\n" + "-"*60)
                response = input(f"\nShow Level {i+1} hint? (y/n): ").strip().lower()
                if response != 'y':
                    break
    
    print("\n" + "="*60)
    print("Remember: Hints are guides, not solutions!")
    print("Try implementing this yourself before looking at the solution.")
    print("="*60 + "\n")


def show_usage():
    """Show usage information"""
    print(__doc__)
    print("\nAvailable hints for common functions:")
    print("-" * 60)
    
    categories = {
        "Lists": ["reverse_list", "find_max", "sum_list"],
        "Strings": ["is_palindrome", "count_vowels"],
        "Dicts": ["dict_invert", "merge_dicts"],
        "Algorithms": ["bubble_sort", "binary_search", "fibonacci"],
        "OOP": ["Stack", "Queue"],
        "Recursion": ["factorial"]
    }
    
    for category, functions in categories.items():
        print(f"\n{category}:")
        for func in functions:
            print(f"  - {func}")
    
    print("\nFor other functions, generic hints will be provided.")
    print()


def main():
    """Main function"""
    if len(sys.argv) < 3:
        show_usage()
        return
    
    challenge_file = sys.argv[1]
    function_name = sys.argv[2]
    
    show_hint(challenge_file, function_name)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Back to coding!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
