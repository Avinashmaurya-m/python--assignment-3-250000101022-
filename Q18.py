# Assignment 3 - Question 18
# Run this file with Python 3.

sentence = input("Enter a sentence: ")
words = sentence.split()
print("Longest word =", max(words, key=len) if words else "No words")
