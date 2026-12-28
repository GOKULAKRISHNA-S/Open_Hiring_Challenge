# Question:
# Write a Python program to check whether a given number
# is positive, negative or zero.
#
# Example:
# Input: 12
# Output: Positive number
#
# Input: -7
# Output: Negative number
#
# Input: 0
# Output: Zero

num = float(input("Enter a number: "))

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")
