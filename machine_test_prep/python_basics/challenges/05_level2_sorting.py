"""
🟡 LEVEL 2: Sorting & Lambda Functions (15 minutes)

CHALLENGE: Sorting is VERY common in machine tests!

TASKS:
1. sort_by_length(words) - Sort list of strings by length
2. sort_by_second(tuples_list) - Sort list of tuples by second element
3. top_n_students(students, n) - Return top n students by score
   students = [{"name": "John", "score": 85}, ...]
4. custom_sort(lst) - Sort: evens first (ascending), then odds (descending)

EXAMPLES:
sort_by_length(["apple", "pie", "banana"]) -> ["pie", "apple", "banana"]
sort_by_second([(1, 3), (2, 1), (3, 2)]) -> [(2, 1), (3, 2), (1, 3)]
top_n_students([{"name": "A", "score": 90}, {"name": "B", "score": 85}], 1) 
    -> [{"name": "A", "score": 90}]
custom_sort([3, 1, 4, 2, 5]) -> [2, 4, 5, 3, 1]

⏱️ START YOUR TIMER NOW!
"""

def sort_by_length(words):
    """Sort list of strings by length"""
    pass  # TODO: Implement this


def sort_by_second(tuples_list):
    """Sort list of tuples by second element"""
    pass  # TODO: Implement this


def top_n_students(students, n):
    """Return top n students by score (highest first)"""
    pass  # TODO: Implement this


def custom_sort(lst):
    """Sort: evens first (ascending), then odds (descending)"""
    pass  # TODO: Implement this


if __name__ == "__main__":
    print("Testing sort_by_length:", sort_by_length(["apple", "pie", "banana"]))
    print("Testing sort_by_second:", sort_by_second([(1, 3), (2, 1), (3, 2)]))
    
    students = [{"name": "Alice", "score": 90}, {"name": "Bob", "score": 85}, {"name": "Charlie", "score": 95}]
    print("Testing top_n_students:", top_n_students(students, 2))
    
    print("Testing custom_sort:", custom_sort([3, 1, 4, 2, 5]))
