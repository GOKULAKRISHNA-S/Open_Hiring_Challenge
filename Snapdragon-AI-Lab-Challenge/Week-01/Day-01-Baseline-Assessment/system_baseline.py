student_name = input("Enter student name: ")
computing_score = float(input("Enter Computing score (out of 20): "))
digital_safety_score = float(input("Enter Digital Safety score (out of 15): "))
programming_score = float(input("Enter Programming score (out of 10): "))

max_total = 45
total_score = computing_score + digital_safety_score + programming_score
percentage = (total_score / max_total) * 100

print("\nBaseline Assessment Summary")
print("Student:", student_name)
print("Computing:", computing_score, "/ 20")
print("Digital Safety:", digital_safety_score, "/ 15")
print("Programming:", programming_score, "/ 10")
print("Total:", total_score, "/", max_total)
print("Percentage:", round(percentage, 2), "%")

if percentage >= 85:
    print("Performance: Strong foundation")
elif percentage >= 65:
    print("Performance: Good baseline")
elif percentage >= 40:
    print("Performance: Fair start")
else:
    print("Performance: Needs review of fundamentals")
