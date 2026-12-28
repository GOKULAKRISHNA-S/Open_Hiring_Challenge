# Day 01 — Programming Baseline Assessment (Python)

**Total Questions:** 10  
**Marks:** 1 mark per question (Total: 10 marks)  
**Instructions:** Read each question and try to write or trace the answer on your own **before** checking the sample answer.

---

### Question 1 (Variables)
Create variables to store a student's name (`"Ananya"`), age (`19`), and CGPA (`8.75`), and print them.

**Answer:**
```python
name = "Ananya"
age = 19
cgpa = 8.75

print("Name:", name)
print("Age:", age)
print("CGPA:", cgpa)
```

---

### Question 2 (Data Types)
What are the data types of the following values in Python: `42`, `3.14`, `"AI Lab"`, `False`?

**Answer:**
- `42` → `int` (integer)
- `3.14` → `float` (decimal number)
- `"AI Lab"` → `str` (string)
- `False` → `bool` (boolean)

---

### Question 3 (Input and Output)
Write a Python snippet that asks the user for their city and prints `"Welcome to <city>"`.

**Answer:**
```python
city = input("Enter your city: ")
print("Welcome to", city)
```

---

### Question 4 (Operators)
What will be the output of the following code?
```python
a = 17
b = 5
print(a // b)
print(a % b)
```

**Answer:**
```text
3
2
```
- `//` gives the floor division quotient (`17 // 5 = 3`).
- `%` gives the remainder (`17 % 5 = 2`).

---

### Question 5 (If-Else)
Write a Python program to check whether a number entered by the user is even or odd.

**Answer:**
```python
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")
```

---

### Question 6 (For Loop)
Write a `for` loop to print the numbers from `1` to `5`.

**Answer:**
```python
for i in range(1, 6):
    print(i)
```

---

### Question 7 (While Loop)
Write a `while` loop to print a countdown from `5` down to `1`.

**Answer:**
```python
count = 5

while count >= 1:
    print(count)
    count = count - 1
```

---

### Question 8 (Lists)
Given `marks = [70, 85, 90, 60]`, print the first item, the last item, and the total number of items in the list.

**Answer:**
```python
marks = [70, 85, 90, 60]

print("First:", marks[0])
print("Last:", marks[-1])
print("Count:", len(marks))
```
Output: `First: 70`, `Last: 60`, `Count: 4`.

---

### Question 9 (Strings)
Given `word = "Snapdragon"`, print it in uppercase and print its length.

**Answer:**
```python
word = "Snapdragon"

print(word.upper())
print(len(word))
```
Output: `SNAPDRAGON` and `10`.

---

### Question 10 (Basic Problem Solving)
Write a Python program to find the largest of two numbers entered by the user (or report if they are equal).

**Answer:**
```python
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if num1 > num2:
    print("Largest number:", num1)
elif num2 > num1:
    print("Largest number:", num2)
else:
    print("Both numbers are equal")
```
