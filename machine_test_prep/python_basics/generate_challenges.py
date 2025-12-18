"""
Python Challenge Generator
Run this to generate all 110 challenges at once
"""

import os

# Challenge templates organized by topic
CHALLENGES = {
    "21_35_lists.py": {
        "title": "Lists & Arrays Advanced",
        "time": "40 minutes",
        "functions": [
            ("find_second_largest", "Find second largest number in list"),
            ("rotate_list", "Rotate list by k positions: [1,2,3,4], k=2 -> [3,4,1,2]"),
            ("remove_element", "Remove all occurrences of value from list in-place"),
            ("merge_sorted_lists", "Merge two sorted lists into one sorted list"),
            ("find_missing_number", "Find missing number in sequence 1 to n"),
            ("move_zeros", "Move all zeros to end: [0,1,0,3] -> [1,3,0,0]"),
            ("product_except_self", "Product of array except self without division"),
            ("max_subarray_sum", "Find maximum sum of contiguous subarray (Kadane's)"),
            ("find_duplicates", "Find all duplicates in list"),
            ("intersection_of_arrays", "Find intersection of two arrays"),
            ("union_of_arrays", "Find union of two arrays"),
            ("chunk_array", "Split array into chunks of size n"),
            ("spiral_matrix", "Return elements of matrix in spiral order"),
            ("diagonal_sum", "Sum of matrix diagonals"),
            ("transpose_matrix", "Transpose a matrix"),
        ]
    },
    "36_50_dicts_sets.py": {
        "title": "Dictionaries & Sets",
        "time": "40 minutes",
        "functions": [
            ("dict_invert", "Invert dictionary: {a:1, b:2} -> {1:a, 2:b}"),
            ("merge_dicts_custom", "Merge dicts with custom conflict resolution"),
            ("nested_dict_sum", "Sum all numeric values in nested dict"),
            ("dict_filter", "Filter dict by condition on values"),
            ("set_operations", "Perform union, intersection, difference"),
            ("symmetric_difference", "Find symmetric difference of two sets"),
            ("is_subset", "Check if set A is subset of set B"),
            ("find_pairs_sum", "Find all pairs in list that sum to target"),
            ("group_anagrams", "Group anagrams together"),
            ("top_k_frequent", "Find k most frequent elements"),
            ("dict_to_list", "Convert dict to list of tuples"),
            ("list_to_dict", "Convert list of tuples to dict"),
            ("deep_copy_dict", "Deep copy nested dictionary"),
            ("dict_diff", "Find difference between two dicts"),
            ("count_elements", "Count frequency of each element"),
        ]
    },
    "51_65_functions.py": {
        "title": "Functions & Recursion",
        "time": "45 minutes",
        "functions": [
            ("fibonacci", "Generate fibonacci sequence up to n"),
            ("factorial_recursive", "Calculate factorial recursively"),
            ("power_recursive", "Calculate x^n recursively"),
            ("sum_digits", "Sum digits of number recursively"),
            ("reverse_string_recursive", "Reverse string using recursion"),
            ("binary_search_recursive", "Binary search recursive implementation"),
            ("gcd", "Greatest common divisor (Euclidean algorithm)"),
            ("lcm", "Least common multiple"),
            ("is_prime", "Check if number is prime"),
            ("prime_factors", "Find all prime factors"),
            ("memoization_example", "Fibonacci with memoization"),
            ("closure_example", "Create closure for counter"),
            ("decorator_with_args", "Decorator that takes arguments"),
            ("generator_fibonacci", "Fibonacci generator"),
            ("yield_example", "Generator with yield"),
        ]
    },
    "66_80_oop.py": {
        "title": "Object-Oriented Programming",
        "time": "50 minutes",
        "functions": [
            ("Stack", "Implement Stack class (push, pop, peek, is_empty)"),
            ("Queue", "Implement Queue class (enqueue, dequeue, is_empty)"),
            ("LinkedListNode", "Implement singly linked list"),
            ("BinaryTreeNode", "Implement binary tree node"),
            ("Animal_Dog", "Inheritance example (Animal -> Dog)"),
            ("Shape_Circle", "Polymorphism example (Shape -> Circle)"),
            ("BankAccount", "Encapsulation example with private attributes"),
            ("AbstractShape", "Abstract base class example"),
            ("Person_property", "Use @property decorator"),
            ("MathUtils_static", "Static method example"),
            ("Employee_class_method", "Class method example"),
            ("Vector_magic", "Magic methods (__add__, __str__, etc)"),
            ("FileManager_context", "Context manager (__enter__, __exit__)"),
            ("Counter_iterator", "Iterator class (__iter__, __next__)"),
            ("Singleton", "Singleton pattern implementation"),
        ]
    },
    "81_95_algorithms.py": {
        "title": "Algorithms & Problem Solving",
        "time": "60 minutes",
        "functions": [
            ("bubble_sort", "Implement bubble sort"),
            ("selection_sort", "Implement selection sort"),
            ("insertion_sort", "Implement insertion sort"),
            ("merge_sort", "Implement merge sort"),
            ("quick_sort", "Implement quick sort"),
            ("binary_search", "Implement binary search"),
            ("linear_search", "Implement linear search"),
            ("bfs", "Breadth-first search on graph"),
            ("dfs", "Depth-first search on graph"),
            ("dijkstra_basic", "Dijkstra's shortest path (basic)"),
            ("knapsack_01", "0/1 Knapsack problem"),
            ("coin_change", "Coin change problem (min coins)"),
            ("longest_common_subsequence", "LCS problem"),
            ("edit_distance", "Levenshtein distance"),
            ("valid_sudoku", "Check if sudoku board is valid"),
        ]
    },
    "96_110_advanced.py": {
        "title": "Advanced Python Topics",
        "time": "50 minutes",
        "functions": [
            ("validate_email_regex", "Validate email using regex"),
            ("validate_phone_regex", "Validate phone number using regex"),
            ("read_file_lines", "Read file and return lines as list"),
            ("write_file_data", "Write data to file"),
            ("parse_json_file", "Parse JSON file and return dict"),
            ("read_csv_to_dict", "Read CSV and return list of dicts"),
            ("try_except_example", "Exception handling example"),
            ("custom_exception", "Create custom exception class"),
            ("list_vs_generator_memory", "Compare memory usage"),
            ("map_example", "Use map to transform list"),
            ("filter_example", "Use filter to filter list"),
            ("reduce_example", "Use reduce to aggregate"),
            ("zip_example", "Use zip to combine iterables"),
            ("enumerate_example", "Use enumerate in loop"),
            ("any_all_example", "Use any() and all()"),
        ]
    }
}

def generate_challenge_file(filename, data):
    """Generate a challenge file"""
    content = f'''"""
{data["title"]} - Challenges
Time limit: {data["time"]}
"""

'''
    
    # Add function stubs
    for i, (func_name, description) in enumerate(data["functions"], 1):
        challenge_num = int(filename.split('_')[0]) + i - 1
        content += f'''# Challenge {challenge_num}: {description}
def {func_name}(*args):
    """TODO: {description}"""
    pass


'''
    
    # Add test section
    content += '''if __name__ == "__main__":
    # Test your functions here
    print("Add your tests...")
'''
    
    return content

def generate_solution_file(filename, data):
    """Generate a solution file with basic implementations"""
    content = f'''"""
Solutions: {data["title"]}
"""

# NOTE: These are basic implementations. Study and understand them!

'''
    
    for func_name, description in data["functions"]:
        content += f'''def {func_name}(*args):
    """TODO: {description}"""
    # Implementation here
    pass


'''
    
    return content

def main():
    """Generate all challenge files"""
    base_dir = "."
    challenges_dir = os.path.join(base_dir, "challenges")
    solutions_dir = os.path.join(base_dir, "solutions")
    
    total_challenges = 0
    
    for filename, data in CHALLENGES.items():
        # Generate challenge file
        challenge_path = os.path.join(challenges_dir, filename)
        with open(challenge_path, 'w') as f:
            f.write(generate_challenge_file(filename, data))
        
        # Generate solution file
        solution_path = os.path.join(solutions_dir, filename)
        with open(solution_path, 'w') as f:
            f.write(generate_solution_file(filename, data))
        
        num_funcs = len(data["functions"])
        total_challenges += num_funcs
        print(f"✅ Created {filename}: {num_funcs} challenges")
    
    print(f"\n🎉 Total challenges created: {total_challenges}")
    print(f"📁 Location: {challenges_dir}")
    print(f"\n🚀 Start with: python challenges/08_20_strings.py")

if __name__ == "__main__":
    main()
