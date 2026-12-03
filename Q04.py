# Assignment 3 - Question 4
# Run this file with Python 3.

text = input("Enter a string: ")
reversed_text = ""
for ch in text:
    reversed_text = ch + reversed_text
print("Reversed =", reversed_text)
