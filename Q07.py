# Assignment 3 - Question 7
# Run this file with Python 3.

text = input("Enter a string: ")
digits = sum(ch.isdigit() for ch in text)
alphabets = sum(ch.isalpha() for ch in text)
special = sum(not ch.isalnum() and not ch.isspace() for ch in text)
print("Digits =", digits, "Alphabets =", alphabets, "Special characters =", special)
