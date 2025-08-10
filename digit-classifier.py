#  Write a function that takes an integer and returns:- 'Even and divisible by 3' if it's both even and divisible by 3,- 'Even' if only even,- 'Odd' if it's odd,- 'Zero' if it’s 0


def digit_classifier(n):
    if n == 0:
        return 'Zero'
    elif n % 2 == 0 and n % 3 == 0:
        return 'Even and divisible by 3'
    elif n % 2 == 0:
        return 'Even'
    else:
        return 'Odd'

# example usage
print(digit_classifier(0))   
print(digit_classifier(4))   
print(digit_classifier(6))   
print(digit_classifier(5))   