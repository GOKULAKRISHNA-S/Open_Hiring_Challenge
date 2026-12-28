# Question:
# Write a Python program to check whether a given year
# is a leap year or not.
#
# Rule:
# A year is a leap year if it is divisible by 4 and not divisible by 100,
# OR if it is divisible by 400.
#
# Example:
# Input: 2024
# Output: Leap year
#
# Input: 1900
# Output: Not a leap year

year = int(input("Enter a year: "))

if year <= 0:
    print("Invalid year. Please enter a positive year.")
elif (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(year, "is a Leap year")
else:
    print(year, "is Not a leap year")
