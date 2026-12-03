# Assignment 3 - Question 30
# Run this file with Python 3.

numbers = [1, 2, 3, 4, 5, 6]
even = sum(n % 2 == 0 for n in numbers)
odd = sum(n % 2 != 0 for n in numbers)
print("Even =", even, "Odd =", odd)
