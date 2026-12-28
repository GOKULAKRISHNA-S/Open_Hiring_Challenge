import os

folder_name = input("Enter folder name: ").strip()
file_name = input("Enter file name: ").strip()

if not os.path.exists(folder_name):
    os.mkdir(folder_name)

file_path = os.path.join(folder_name, file_name)

file = open(file_path, "w")
file.write("Snapdragon AI Lab Challenge 2026 - Day 4\n")
file.write("Topic: Command Line and File Navigation\n")
file.write("Practised PowerShell commands for files and directories.\n")
file.close()

file = open(file_path, "r")
content = file.read()
file.close()

print("\nFile:", file_path)
print(content)
