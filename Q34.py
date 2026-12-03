# Assignment 3 - Question 34
# Run this file with Python 3.

items = [10, 20, 30, 40]
index = int(input("Index to remove: "))
if -len(items) <= index < len(items):
    removed = items.pop(index)
    print("Removed:", removed)
print(items)
