# Question:
# Write a Python program to generate the multiplication table
# for a given integer from 1 to 10 using a for loop.
#
# Example:
# Input: 7
# Output:
# 7 x 1 = 7
# 7 x 2 = 14
# ...
# 7 x 10 = 70

num = int(input("Enter a number: "))

print("Multiplication Table of", num)
for i in range(1, 11):
    print(num, "x", i, "=", num * i)
