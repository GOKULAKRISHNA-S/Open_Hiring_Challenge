tools = [
    "Python 3",
    "Visual Studio Code",
    "Git",
    "Google Chrome",
    "Windows PowerShell",
    "Jupyter Notebook (Optional)"
]

installed_count = 0
missing_tools = []

for tool in tools:
    answer = input("Is " + tool + " installed? (yes/no): ").strip().lower()
    if answer == "yes":
        installed_count = installed_count + 1
    else:
        missing_tools.append(tool)

print("\nTotal tools checked:", len(tools))
print("Installed:", installed_count)
print("Missing:", len(missing_tools))

if len(missing_tools) > 0:
    print("Tools to install:")
    for item in missing_tools:
        print("-", item)
