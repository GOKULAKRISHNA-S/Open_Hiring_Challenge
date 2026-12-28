# Odoo Make-A-Ton 9.0 - Day 1: Logical Reasoning Assessment


# Question 1 (Number Pattern):
# Find the next number in the sequence: 3, 6, 12, 24, ?
sequence = [3, 6, 12, 24]
answer1 = sequence[3] * 2
print("Q1 - Number Pattern (3, 6, 12, 24, ?):", answer1)


# Question 2 (Logical Reasoning):
# Statement 1: All Python scripts can be executed by an interpreter.
# Statement 2: Some software bugs occur in Python scripts.
# Question: Are all software bugs caused by Python scripts?

answer2 = "No"
print("Q2 - Logical Reasoning:", answer2)


# Question 3 (Mathematical Reasoning):
# A developer completes 1 module in 4 hours.
# Working at the same constant rate, how many hours will 2 developers take
# to complete 3 identical modules in parallel?

modules = 3
hours_per_module = 4
developers = 2
total_hours = modules * hours_per_module
answer3 = total_hours // developers
print("Q3 - Mathematical Reasoning (hours needed):", answer3)


# Question 4 (Sequence Problem):
# Find the next number in the sequence: 2, 5, 10, 17, 26, ?

n = 6
answer4 = (n * n) + 1
print("Q4 - Sequence Problem (2, 5, 10, 17, 26, ?):", answer4)


# Question 5 (Basic Algorithmic Thinking):
# How many comparisons does binary search take in the worst case
# to search through a sorted list of 32 elements?

remaining = 32
comparisons = 0

while remaining > 0:
    comparisons = comparisons + 1
    remaining = remaining // 2

print("Q5 - Algorithmic Thinking (worst-case comparisons for 32 items):", comparisons)
