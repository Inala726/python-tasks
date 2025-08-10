# Write a function that takes a number and returns its reverse without converting it to a string.

def reverse_number(n):
    reversed_num = 0
    while n > 0:
        digit = n % 10  # Get the last digit of n
        reversed_num = reversed_num * 10 + digit  # This shifts the current digits of reversed_num left and adds the new digit
        n //= 10              # This removes the last digit from n
    return reversed_num

# Example usage:
print(reverse_number(12345))  