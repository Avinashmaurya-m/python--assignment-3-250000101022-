# Assignment 3 - Question 49
# Run this file with Python 3.

items = (1, 2, 3)
try:
    items[0] = 10
except TypeError:
    print("Tuple is immutable.")
modified = items + (4,)
print("Modified tuple:", modified)
