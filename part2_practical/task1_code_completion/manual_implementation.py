"""
Task 1: AI-Powered Code Completion - Manual Implementation
Author: Tracy
Description: Manually written function to sort a list of dictionaries by a specific key
"""

def sort_dict_list_manual(dict_list, sort_key, reverse=False):
    """
    Sorts a list of dictionaries by a specific key.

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

    Example:
    --------
    >>> students = [
    ...     {'name': 'Alice', 'grade': 85},
    ...     {'name': 'Bob', 'grade': 92},
    ...     {'name': 'Charlie', 'grade': 78}
    ... ]
    >>> sort_dict_list_manual(students, 'grade', reverse=True)
    [{'name': 'Bob', 'grade': 92}, {'name': 'Alice', 'grade': 85}, {'name': 'Charlie', 'grade': 78}]
    """
    # Check if the list is empty
    if not dict_list:
        return []

    # Check if the sort_key exists in all dictionaries
    for item in dict_list:
        if sort_key not in item:
            raise KeyError(f"Key '{sort_key}' not found in dictionary: {item}")

    # Create a copy to avoid modifying the original list
    result = dict_list.copy()

    # Manual bubble sort implementation
    # This is a straightforward but not the most efficient approach
    n = len(result)
    for i in range(n):
        for j in range(0, n - i - 1):
            # Compare adjacent elements
            if reverse:
                # Sort in descending order
                if result[j][sort_key] < result[j + 1][sort_key]:
                    # Swap elements
                    result[j], result[j + 1] = result[j + 1], result[j]
            else:
                # Sort in ascending order
                if result[j][sort_key] > result[j + 1][sort_key]:
                    # Swap elements
                    result[j], result[j + 1] = result[j + 1], result[j]

    return result


# Test the function
if __name__ == "__main__":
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
    print("\nSorted by grade (ascending):")
    sorted_students = sort_dict_list_manual(students, 'grade')
    for student in sorted_students:
        print(f"  {student}")

    print("\n" + "="*50)

    # Sort by grade (descending)
    print("\nSorted by grade (descending):")
    sorted_students_desc = sort_dict_list_manual(students, 'grade', reverse=True)
    for student in sorted_students_desc:
        print(f"  {student}")

    print("\n" + "="*50)

    # Sort by name (alphabetically)
    print("\nSorted by name (alphabetically):")
    sorted_by_name = sort_dict_list_manual(students, 'name')
    for student in sorted_by_name:
        print(f"  {student}")

    print("\n" + "="*50)

    # Test with products
    products = [
        {'product': 'Laptop', 'price': 1200, 'stock': 5},
        {'product': 'Mouse', 'price': 25, 'stock': 50},
        {'product': 'Keyboard', 'price': 75, 'stock': 30},
        {'product': 'Monitor', 'price': 300, 'stock': 12}
    ]

    print("\nProducts sorted by price:")
    sorted_products = sort_dict_list_manual(products, 'price')
    for product in sorted_products:
        print(f"  {product}")

    print("\n[SUCCESS] Manual implementation test completed successfully!")
