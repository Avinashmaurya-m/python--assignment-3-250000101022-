# Assignment 3 - Question 37
# Run this file with Python 3.

numbers = [10, 40, 20, 40, 30]
unique = sorted(set(numbers), reverse=True)
print("Second largest =", unique[1] if len(unique) >= 2 else "Not available")
