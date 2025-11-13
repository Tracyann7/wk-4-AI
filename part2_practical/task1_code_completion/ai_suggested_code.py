"""
Task 1: AI-Powered Code Completion - AI-Suggested Implementation
Author: Tracy (with simulated AI assistance)
Description: AI-optimized function to sort a list of dictionaries by a specific key
             This version uses Python's built-in sorted() function for better performance
"""

def sort_dict_list_ai(dict_list, sort_key, reverse=False):
    """
    Sorts a list of dictionaries by a specific key using Python's built-in sorting.

    This AI-suggested implementation leverages Python's highly optimized Timsort
    algorithm, which has O(n log n) time complexity and is much faster than
    manual bubble sort for larger datasets.

    Parameters:
    -----------
    dict_list : list
        List of dictionaries to be sorted
    sort_key : str
        The key to sort by
    reverse : bool, optional
        If True, sort in descending order. Default is False (ascending)

    Returns:
    --------
    list
        Sorted list of dictionaries

    Raises:
    -------
    KeyError
        If sort_key doesn't exist in any dictionary
    TypeError
        If the values for sort_key are not comparable

    Example:
    --------
    >>> students = [
    ...     {'name': 'Alice', 'grade': 85},
    ...     {'name': 'Bob', 'grade': 92},
    ...     {'name': 'Charlie', 'grade': 78}
    ... ]
    >>> sort_dict_list_ai(students, 'grade', reverse=True)
    [{'name': 'Bob', 'grade': 92}, {'name': 'Alice', 'grade': 85}, {'name': 'Charlie', 'grade': 78}]
    """
    # Early return for empty list
    if not dict_list:
        return []

    # Use Python's built-in sorted() with lambda key function
    # This is more Pythonic and significantly faster than manual sorting
    try:
        return sorted(dict_list, key=lambda x: x[sort_key], reverse=reverse)
    except KeyError:
        raise KeyError(f"Key '{sort_key}' not found in one or more dictionaries")
    except TypeError as e:
        raise TypeError(f"Cannot compare values for key '{sort_key}': {e}")


# Alternative implementation using operator.itemgetter (even more optimized)
from operator import itemgetter

def sort_dict_list_ai_optimized(dict_list, sort_key, reverse=False):
    """
    Even more optimized version using operator.itemgetter.

    itemgetter is implemented in C and is faster than lambda functions
    for simple key access operations.

    Parameters are the same as sort_dict_list_ai()
    """
    if not dict_list:
        return []

    try:
        return sorted(dict_list, key=itemgetter(sort_key), reverse=reverse)
    except KeyError:
        raise KeyError(f"Key '{sort_key}' not found in one or more dictionaries")
    except TypeError as e:
        raise TypeError(f"Cannot compare values for key '{sort_key}': {e}")


# Advanced AI-suggested feature: Multi-key sorting
def sort_dict_list_multi_key(dict_list, sort_keys, reverse=False):
    """
    AI-suggested advanced feature: Sort by multiple keys.

    Useful when you need to sort by primary key, then by secondary key
    for items with equal primary key values.

    Parameters:
    -----------
    dict_list : list
        List of dictionaries to be sorted
    sort_keys : list of str
        List of keys to sort by (in priority order)
    reverse : bool, optional
        If True, sort in descending order for all keys

    Example:
    --------
    >>> students = [
    ...     {'name': 'Alice', 'grade': 85, 'age': 20},
    ...     {'name': 'Bob', 'grade': 85, 'age': 22},
    ...     {'name': 'Charlie', 'grade': 78, 'age': 21}
    ... ]
    >>> # Sort by grade first, then by age for students with same grade
    >>> sort_dict_list_multi_key(students, ['grade', 'age'])
    """
    if not dict_list:
        return []

    return sorted(dict_list, key=lambda x: [x[key] for key in sort_keys], reverse=reverse)


# Test the AI-suggested implementations
if __name__ == "__main__":
    import time

    # Test data: List of student records
    students = [
        {'name': 'Alice', 'grade': 85, 'age': 20},
        {'name': 'Bob', 'grade': 92, 'age': 22},
        {'name': 'Charlie', 'grade': 78, 'age': 21},
        {'name': 'Diana', 'grade': 88, 'age': 19},
        {'name': 'Eve', 'grade': 95, 'age': 20}
    ]

    print("Original list:")
    for student in students:
        print(f"  {student}")

    print("\n" + "="*50)

    # Sort by grade (ascending)
    print("\nSorted by grade (ascending) - AI Method:")
    sorted_students = sort_dict_list_ai(students, 'grade')
    for student in sorted_students:
        print(f"  {student}")

    print("\n" + "="*50)

    # Sort by grade (descending)
    print("\nSorted by grade (descending) - AI Method:")
    sorted_students_desc = sort_dict_list_ai(students, 'grade', reverse=True)
    for student in sorted_students_desc:
        print(f"  {student}")

    print("\n" + "="*50)

    # Demonstrate optimized version
    print("\nSorted by name (optimized with itemgetter):")
    sorted_by_name = sort_dict_list_ai_optimized(students, 'name')
    for student in sorted_by_name:
        print(f"  {student}")

    print("\n" + "="*50)

    # Demonstrate multi-key sorting
    print("\nMulti-key sort (by grade, then by age):")
    multi_sorted = sort_dict_list_multi_key(students, ['grade', 'age'])
    for student in multi_sorted:
        print(f"  {student}")

    print("\n" + "="*50)

    # Performance comparison with larger dataset
    print("\nPerformance Test (1000 items):")
    large_dataset = [{'id': i, 'value': i % 100} for i in range(1000, 0, -1)]

    # Import manual implementation for comparison
    import sys
    import os
    # Add parent directory to path to import manual implementation
    sys.path.insert(0, os.path.dirname(__file__))
    from manual_implementation import sort_dict_list_manual

    # Time manual implementation
    start = time.time()
    manual_result = sort_dict_list_manual(large_dataset, 'value')
    manual_time = time.time() - start

    # Time AI implementation
    start = time.time()
    ai_result = sort_dict_list_ai(large_dataset, 'value')
    ai_time = time.time() - start

    # Time optimized AI implementation
    start = time.time()
    ai_optimized_result = sort_dict_list_ai_optimized(large_dataset, 'value')
    ai_optimized_time = time.time() - start

    print(f"  Manual implementation (Bubble Sort): {manual_time:.4f} seconds")
    print(f"  AI implementation (sorted + lambda): {ai_time:.4f} seconds")
    print(f"  AI optimized (sorted + itemgetter): {ai_optimized_time:.4f} seconds")
    print(f"  Speedup (AI vs Manual): {manual_time/ai_time:.1f}x faster")
    print(f"  Speedup (Optimized vs Manual): {manual_time/ai_optimized_time:.1f}x faster")

    print("\n[SUCCESS] AI-suggested implementation test completed successfully!")
