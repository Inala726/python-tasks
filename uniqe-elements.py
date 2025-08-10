#  Write a function that returns True if all elements in a list are unique, otherwise False

def all_unique(elements):
    seen = set()
    for elem in elements:
        if elem in seen:
            return False
        seen.add(elem)
    return True

# example usage
print(all_unique([1, 2, 3, 4]))  # Output: True
print(all_unique([1, 2, 2, 4]))  # Output: False