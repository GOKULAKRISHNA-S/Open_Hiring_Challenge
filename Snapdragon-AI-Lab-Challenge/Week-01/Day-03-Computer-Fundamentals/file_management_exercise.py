file = open("computer_notes.txt", "w")
file.write("Day 3 - Computer Fundamentals Notes\n")
file.write("CPU: Executes instructions and performs calculations.\n")
file.write("RAM: Temporary fast memory cleared when power turns off.\n")
file.write("SSD: Fast permanent storage with no moving parts.\n")
file.close()

file = open("computer_notes.txt", "r")
initial_content = file.read()
file.close()

print("Initial contents:")
print(initial_content)

file = open("computer_notes.txt", "a")
file.write("OS: Manages hardware, memory, files, and running programs.\n")
file.close()

file = open("computer_notes.txt", "r")
updated_content = file.read()
file.close()

print("Updated contents:")
print(updated_content)
