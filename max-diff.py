# Write a function that returns the maximum difference between any two elements in a list, with the larger element coming after the smaller one

def max_difference(arr):
    if not arr or len(arr) < 2:
        return 0

    min_element = arr[0]
    max_diff = 0

    for i in range(1, len(arr)):
        if arr[i] < min_element:
            min_element = arr[i]
        else:
            max_diff = max(max_diff, arr[i] - min_element)

    return max_diff

# Example usage
print(max_difference([3, 5, 1, 7, 9]))  # Output: 8
print(max_difference([9, 7, 5, 3]))     # Output: 0