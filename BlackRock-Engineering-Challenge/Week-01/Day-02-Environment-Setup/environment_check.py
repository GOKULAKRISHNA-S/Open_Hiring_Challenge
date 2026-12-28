
# BlackRock Engineering Challenge
# Week 1 - Day 2: Environment Check

import sys

print("BLACKROCK ENVIRONMENT CHECK")
print("---------------------------")

# Python version
print("Python Version:", sys.version)

# Python executable
print("Python Location:", sys.executable)

# Check required libraries
libraries = ["numpy", "pandas", "matplotlib", "jupyter"]

for library in libraries:
    try:
        module = __import__(library)
        print(library, "- Installed")
    except ImportError:
        print(library, "- Not Installed")