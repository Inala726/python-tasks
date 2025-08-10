#  Write a function that takes a list of integers and returns a new list with all even numbers doubled and odd numbers removed.

def process_numbers(numbers):
    result = []
    for x in numbers:
        if x % 2 == 0:
            result.append(x * 2)
    return result

# example usage
print(process_numbers([1, 2, 3, 4, 5]))  # Output: [4, 8]