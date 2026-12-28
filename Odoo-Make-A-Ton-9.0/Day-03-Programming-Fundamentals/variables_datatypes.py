# Odoo Make-A-Ton 9.0 - Day 3: Variables, Data Types & Type Conversion


# Question 1:
# Write a Python program to store a student's name (string), roll number
# (integer), CGPA (float), and enrollment status (boolean) in variables.
# Print each value and its data type.

student_name = "Gokulakrishna"
roll_number = 250101
cgpa = 9.05
is_enrolled = True

print("--- 1. Student Information ---")
print("Name:", student_name, "| Type:", type(student_name))
print("Roll No:", roll_number, "| Type:", type(roll_number))
print("CGPA:", cgpa, "| Type:", type(cgpa))
print("Enrolled:", is_enrolled, "| Type:", type(is_enrolled))


# Question 2:
# Write a Python program to demonstrate explicit type conversion
# from string to integer, float, and boolean.

raw_score = "92"
score_int = int(raw_score)
score_float = float(score_int)
score_bool = bool(score_int)

print("\n--- 2. Type Conversion ---")
print("Original string:", raw_score, "| Type:", type(raw_score))
print("As int:", score_int, "| Type:", type(score_int))
print("As float:", score_float, "| Type:", type(score_float))
print("As bool:", score_bool, "| Type:", type(score_bool))


# Question 3:
# Write a Python program to convert 30.0 degrees Celsius to Fahrenheit
# and calculate the area and perimeter of a rectangle of length 12.5
# and width 8.0.

celsius = 30.0
fahrenheit = (celsius * 9 / 5) + 32

length = 12.5
width = 8.0
area = length * width
perimeter = 2 * (length + width)

print("\n--- 3. Arithmetic Calculations ---")
print("Temperature:", celsius, "C =", fahrenheit, "F")
print("Rectangle Length:", length, "Width:", width)
print("Area:", area)
print("Perimeter:", perimeter)


# Question 4:
# Write a Python program to calculate the total, average, and percentage
# of three subject marks: Math = 88, Programming = 94, Cloud = 82.

math_marks = 88
programming_marks = 94
cloud_marks = 82

total_marks = math_marks + programming_marks + cloud_marks
average_marks = total_marks / 3
percentage = (total_marks / 300) * 100

print("\n--- 4. Basic Marks Calculation ---")
print("Math:", math_marks, "Programming:", programming_marks, "Cloud:", cloud_marks)
print("Total:", total_marks, "/ 300")
print("Average:", average_marks)
print("Percentage:", percentage, "%")
