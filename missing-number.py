#  Given a list of numbers from 1 to n with one number missing, find the missing number.

def find_missing_number(numbers, n):
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(numbers)
    return expected_sum - actual_sum

# example usages
print(find_missing_number([1, 2, 4, 5], 5))  # Output: 3
print(find_missing_number([1, 3, 4, 5], 5))  # Output: 2