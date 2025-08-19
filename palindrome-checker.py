# Write a function that checks if a number is a palindrome without converting it to a string

def is_palindrome(num):
    if num < 0:
        return False  # Negative numbers won't work
    reversed_num = 0
    original_num = num
    while num > 0:
        digit = num % 10
        reversed_num = reversed_num * 10 + digit
        num //= 10
    return original_num == reversed_num

# Example usage:
# print(is_palindrome(121))  # Output: True
# print(is_palindrome(-121))  # Output: False
# print(is_palindrome(123))   # Output: False


num = 1234
new_str = str(num)
str3 = int(new_str)
print(type(str3))
print(new_str[::-1])