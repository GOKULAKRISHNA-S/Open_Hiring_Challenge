# Odoo Make-A-Ton 9.0 - Day 1: Programming Baseline Assessment


# Question 1:
# Write a Python program to store a student's name, week number,
# percentage, and readiness status in variables and display their
# values along with their data types.

name = "Gokulakrishna"
week = 1
percentage = 100.0
is_ready = True

print("Q1 - Variables and Data Types")
print("Name:", name, "Type:", type(name))
print("Week:", week, "Type:", type(week))
print("Percentage:", percentage, "Type:", type(percentage))
print("Ready:", is_ready, "Type:", type(is_ready))


# Question 2:
# Write a Python program to perform basic arithmetic, comparison,
# and logical operations on two numbers a = 15 and b = 4.
a = 15
b = 4
print("\nQ2 - Operators")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Remainder (Modulo):", a % b)
print("Power (a squared):", a ** 2)
print("Is a greater than b?:", a > b)
print("Are both numbers positive?:", a > 0 and b > 0)


# Question 3:
# Write a Python program to classify a student's score (0 to 100)
# into a grade using if-elif-else statements.

score = 78

print("\nQ3 - Conditional Statements")
if score < 0 or score > 100:
    print("Score:", score, "-> Invalid Score")
elif score >= 90:
    print("Score:", score, "-> Grade: Excellent (A)")
elif score >= 75:
    print("Score:", score, "-> Grade: Good (B)")
elif score >= 50:
    print("Score:", score, "-> Grade: Pass (C)")
else:
    print("Score:", score, "-> Grade: Needs Improvement (D)")


# Question 4:
# Write a Python program to find the sum of all even numbers
# from 1 to 10 using a for loop.

even_sum = 0

for number in range(1, 11):
    if number % 2 == 0:
        even_sum = even_sum + number

print("\nQ4 - Loops")
print("Sum of even numbers from 1 to 10:", even_sum)


# Question 5:
# Write a Python program to convert a temperature from Celsius
# to Fahrenheit using the formula: F = (C * 9 / 5) + 32.

celsius = 25.0
fahrenheit = (celsius * 9 / 5) + 32

print("\nQ5 - Formula Calculation")
print("Celsius:", celsius)
print("Fahrenheit:", fahrenheit)


# Question 6:
# Write a Python program to count the number of vowels in a string,
# count characters excluding spaces, and print the reversed string.

text = "Odoo Make-A-Ton"
vowel_count = 0

for ch in text.lower():
    if ch in "aeiou":
        vowel_count = vowel_count + 1

text_without_spaces = text.replace(" ", "")
char_count = len(text_without_spaces)
reversed_text = text[::-1]

print("\nQ6 - String Operations")
print("Text:", text)
print("Vowel count:", vowel_count)
print("Characters (no spaces):", char_count)
print("Reversed text:", reversed_text)


# Question 7:
# Write a Python program to find the sum, minimum, maximum, and
# average of a list of numbers without using sum(), min(), or max().

numbers = [12, 45, 7, 23, 38]
total = 0
minimum = numbers[0]
maximum = numbers[0]

for num in numbers:
    total = total + num
    if num < minimum:
        minimum = num
    if num > maximum:
        maximum = num

average = total / len(numbers)

print("\nQ7 - List Operations")
print("List:", numbers)
print("Sum:", total)
print("Minimum:", minimum)
print("Maximum:", maximum)
print("Average:", average)


# Question 8:
# Write a Python program to print the first 7 terms of the
# Fibonacci sequence using a while loop.

terms = 7
first = 0
second = 1
count = 0

print("\nQ8 - Fibonacci Sequence (7 terms)")
while count < terms:
    print(first, end=" ")
    next_num = first + second
    first = second
    second = next_num
    count = count + 1
print()
