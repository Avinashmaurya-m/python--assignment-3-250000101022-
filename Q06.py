# Assignment 3 - Question 6
# Run this file with Python 3.

text = input("Enter a string: ")
upper = sum(ch.isupper() for ch in text)
lower = sum(ch.islower() for ch in text)
print("Uppercase =", upper, "Lowercase =", lower)
