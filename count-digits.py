# Write a function that returns the number of digits in a number, without converting it to a string

def count_digits(num):
    if num == 0:
        return 1
    count = 0
    while num > 0:
        num //= 10
        count += 1
    return count

# Example usage:
print(count_digits(12345))  # Output: 5
print(count_digits(0))       # Output: 1