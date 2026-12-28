# Odoo Make-A-Ton 9.0 - Day 3: Input and Output Practice
# Challenge 66 | Domain 2: Software Development & Cloud Technologies


# Question 1:
# Write a Python program to take a student's name and department as input
# and display them clearly.

print("=== Student Information ===")
name = input("Enter student name: ")
department = input("Enter department: ")
print("Name:", name)
print("Department:", department)


# Question 2:
# Write a simple calculator program that reads two numbers and an
# operator (+, -, *, /). Handle division by zero and invalid operators.

print("\n=== Simple Calculator ===")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    print("Result:", num1 + num2)
elif operator == "-":
    print("Result:", num1 - num2)
elif operator == "*":
    print("Result:", num1 * num2)
elif operator == "/":
    if num2 == 0:
        print("Error: Division by zero is not allowed.")
    else:
        print("Result:", num1 / num2)
else:
    print("Invalid operator. Please use +, -, *, or /.")


# Question 3:
# Write a Python program to convert a temperature entered in Celsius
# to Fahrenheit.


print("\n=== Temperature Converter ===")
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9 / 5) + 32
print("Temperature in Fahrenheit:", fahrenheit)


# Question 4:
# Write a Python program to read marks for 3 subjects (each out of 100),
# check if the marks are valid (0 to 100), and display the total,
# average, and percentage.

print("\n=== Marks Calculation ===")
m1 = float(input("Enter marks for Programming (0-100): "))
m2 = float(input("Enter marks for Data Structures (0-100): "))
m3 = float(input("Enter marks for Cloud Basics (0-100): "))

if m1 < 0 or m1 > 100 or m2 < 0 or m2 > 100 or m3 < 0 or m3 > 100:
    print("Invalid marks. Each mark must be between 0 and 100.")
else:
    total = m1 + m2 + m3
    average = total / 3
    percentage = (total / 300) * 100
    print("\n--- Summary for", name, "(", department, ") ---")
    print("Total Marks:", total, "/ 300")
    print("Average:", average)
    print("Percentage:", percentage, "%")
