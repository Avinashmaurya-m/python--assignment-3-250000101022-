# Assignment 3 - Question 33
# Run this file with Python 3.

items = [10, 20, 30, 20]
value = int(input("Value to remove: "))
if value in items:
    items.remove(value)
print(items)
