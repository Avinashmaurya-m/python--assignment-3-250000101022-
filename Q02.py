# Assignment 3 - Question 2
# Run this file with Python 3.

text = input("Enter a string: ")
count = sum(1 for ch in text.lower() if ch in "aeiou")
print("Vowels =", count)
