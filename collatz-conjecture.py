#  Write a function that returns the number of steps it takes to reach 1 using the Collatz rules:- If n is even, divide by 2.- If n is odd, n = 3 * n + 1.

def collatz_conjecture(num):
    steps = 0
    while num != 1:
        if num % 2 == 0:
            num //= 2
        else:
            num = 3 * num + 1
        steps += 1
    return steps

# Example usage:
print(collatz_conjecture(6))  # Output: 8
print(collatz_conjecture(7))  # Output: 16