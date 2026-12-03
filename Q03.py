# Assignment 3 - Question 3
# Run this file with Python 3.

text = input("Enter a string: ")
vowels = sum(1 for ch in text.lower() if ch in "aeiou")
consonants = sum(1 for ch in text.lower() if ch.isalpha() and ch not in "aeiou")
print("Vowels =", vowels, "Consonants =", consonants)
