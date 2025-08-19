# Rank students by average score, breaking ties alphabetically.
#
# Example:
# {'Alice':[90,85,88], 'Bob':[90,85,88], 'Charlie':[95,80,85]}
# Expected Output:
# [('Alice', 87.67), ('Bob', 87.67), ('Charlie', 86.67)]

def rank_students(scores):
    averages = [(name, round(sum(marks)/len(marks),2)) for name, marks in scores.items()]
    # sort by average (descending), then by name (ascending)
    return sorted(averages, key=lambda x: (-x[1], x[0]))

# Example usage:
print(rank_students({'Alice':[90,85,88], 'Bob':[90,85,88], 'Charlie':[95,80,85]}))
# Output: [('Alice', 87.67), ('Bob', 87.67), ('Charlie', 86.67)]
