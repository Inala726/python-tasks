# Write a function to find the second largest number in a list without using sorting.
def find_second_largest(numbers):
    if len(numbers) < 2:
        return None
    
    unique_numbers = list(set(numbers))
    if len(unique_numbers) < 2:
        return None
    
    largest = max(unique_numbers)
    unique_numbers.remove(largest)
    return max(unique_numbers)


# Example usage:
print(find_second_largest([3, 1, 4, 4, 5]))  # Output: 4
print(find_second_largest([10]))  # Output: None