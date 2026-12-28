# Question:
# Write a Python program to check whether a given integer
# is a prime number or not using a for loop and break statement.
#
# Example:
# Input: 17
# Output: Prime Number
#
# Input: 25
# Output: Not Prime

num = int(input("Enter a number: "))

if num <= 1:
    print("Not Prime")
else:
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print("Prime Number")
    else:
        print("Not Prime")
