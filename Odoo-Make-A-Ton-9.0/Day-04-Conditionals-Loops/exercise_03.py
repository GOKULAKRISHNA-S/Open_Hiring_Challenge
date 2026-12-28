# Question:
# Write a Python program to find the factorial of a given number
# using a for loop. Handle negative numbers properly.
#
# Example:
# Input: 5
# Output: Factorial: 120
#
# Input: 0
# Output: Factorial: 1

num = int(input("Enter a number: "))

fact = 1

if num < 0:
    print("Factorial is not defined for negative numbers")
else:
    for i in range(1, num + 1):
        fact = fact * i

    print("Factorial:", fact)
