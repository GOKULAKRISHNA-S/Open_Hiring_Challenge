# Day 04 — 20 Practical PowerShell Exercises

Run these exercises inside a **safe temporary folder** (for example, your `Desktop\` or a dedicated `PracticeLab\` folder). Never delete system files.

---

### Exercise 1: Display current directory
- **Objective:** Find out where your terminal is currently pointing.
- **Command:** `Get-Location` *(or `pwd`)*
- **Explanation:** Prints the full path of your active working directory.
- **Expected Result:** Your current folder path appears on screen.

### Exercise 2: List files
- **Objective:** View all files and folders in the current directory.
- **Command:** `Get-ChildItem` *(or `ls` / `dir`)*
- **Explanation:** Lists every visible item along with its mode, timestamp, size, and name.
- **Expected Result:** A table of files and folders is printed.

### Exercise 3: Create a folder
- **Objective:** Create a safe practice folder.
- **Command:** `mkdir CliPractice`
- **Explanation:** Makes a new directory named `CliPractice`.
- **Expected Result:** `CliPractice` appears in the output and directory listing.

### Exercise 4: Navigate into a folder
- **Objective:** Move into `CliPractice`.
- **Command:** `cd CliPractice`
- **Explanation:** Changes the working directory to `CliPractice`.
- **Expected Result:** Your prompt now ends with `\CliPractice>`.

### Exercise 5: Create a text file
- **Objective:** Create an empty file named `hello.txt`.
- **Command:** `New-Item -Path "hello.txt" -ItemType File`
- **Explanation:** Uses `New-Item` with `-ItemType File` to create a blank text file.
- **Expected Result:** `hello.txt` is created with length `0`.

### Exercise 6: Write content into a file
- **Objective:** Add initial text to `hello.txt`.
- **Command:** `Set-Content -Path "hello.txt" -Value "Day 4 PowerShell Practice"`
- **Explanation:** Writes text into `hello.txt` (overwrites any previous content).
- **Expected Result:** `hello.txt` now stores the sentence.

### Exercise 7: Read a file
- **Objective:** Print the contents of `hello.txt`.
- **Command:** `Get-Content "hello.txt"`
- **Explanation:** Displays all lines in the specified text file.
- **Expected Result:** `Day 4 PowerShell Practice` appears in PowerShell.

### Exercise 8: Append content
- **Objective:** Add a second line without erasing the first line.
- **Command:** `Add-Content -Path "hello.txt" -Value "Appending works safely!"`
- **Explanation:** Adds new text at the end of the file.
- **Expected Result:** `Get-Content "hello.txt"` now displays **both** lines.

### Exercise 9: Copy a file
- **Objective:** Create a duplicate copy of `hello.txt`.
- **Command:** `Copy-Item "hello.txt" "hello_copy.txt"`
- **Explanation:** Keeps the original file and creates a copy named `hello_copy.txt`.
- **Expected Result:** Both `hello.txt` and `hello_copy.txt` exist.

### Exercise 10: Rename a file
- **Objective:** Rename `hello_copy.txt` to `backup.txt`.
- **Command:** `Rename-Item "hello_copy.txt" "backup.txt"`
- **Explanation:** Changes the filename without modifying its text.
- **Expected Result:** `hello_copy.txt` is now `backup.txt`.

### Exercise 11: Move a file
- **Objective:** Create a `Notes` folder and move `backup.txt` into it.
- **Command:** `mkdir Notes; Move-Item "backup.txt" ".\Notes\"`
- **Explanation:** Transfers `backup.txt` from the current folder into `Notes\`.
- **Expected Result:** `backup.txt` is inside `Notes\` and no longer in the parent folder.

### Exercise 12: Create nested directories
- **Objective:** Create `Projects\Week1\Logs` in one command.
- **Command:** `New-Item -Path "Projects\Week1\Logs" -ItemType Directory -Force`
- **Explanation:** PowerShell creates missing parent folders automatically with `-ItemType Directory`.
- **Expected Result:** `Projects\Week1\Logs` exists cleanly.

### Exercise 13: Display current date
- **Objective:** Check today's date and time.
- **Command:** `Get-Date`
- **Explanation:** Returns the current system date and time.
- **Expected Result:** Full date/time string is printed.

### Exercise 14: Display system information
- **Objective:** View concise OS and memory details.
- **Command:** `Get-ComputerInfo -Property OsName, OsVersion, CsTotalPhysicalMemory`
- **Explanation:** Filters `Get-ComputerInfo` output to key hardware/OS fields.
- **Expected Result:** Prints your Windows name, version, and RAM in bytes.

### Exercise 15: Check Python version
- **Objective:** Verify Python is installed and accessible.
- **Command:** `python --version`
- **Explanation:** Prints the active Python version on `PATH`.
- **Expected Result:** `Python 3.x.x`

### Exercise 16: Check Git version
- **Objective:** Verify Git is installed and accessible.
- **Command:** `git --version`
- **Explanation:** Prints the active Git version.
- **Expected Result:** `git version 2.xx.x.windows.1`

### Exercise 17: Search for files
- **Objective:** Find all `.txt` files inside `CliPractice` and its subfolders.
- **Command:** `Get-ChildItem -Filter "*.txt" -Recurse`
- **Explanation:** Recursively searches subdirectories matching the wildcard pattern `*.txt`.
- **Expected Result:** Lists `hello.txt` and `Notes\backup.txt`.

### Exercise 18: Delete a test file
- **Objective:** Safely remove a temporary test file.
- **Command:** `New-Item "temp.txt" -ItemType File; Remove-Item "temp.txt"`
- **Explanation:** Creates a harmless test file and permanently removes it.
- **Expected Result:** `temp.txt` is no longer present in `ls`.

### Exercise 19: List folder contents
- **Objective:** Inspect everything inside the `Notes` subfolder.
- **Command:** `Get-ChildItem ".\Notes"`
- **Explanation:** Targets a specific path without leaving your current directory.
- **Expected Result:** Lists `backup.txt`.

### Exercise 20: Create a complete practice directory structure
- **Objective:** Build a mini project tree (`MiniApp\src`, `MiniApp\docs`, `MiniApp\evidence`) with a `README.md`.
- **Command:**
  ```powershell
  New-Item -Path "MiniApp\src","MiniApp\docs","MiniApp\evidence" -ItemType Directory -Force
  Set-Content -Path "MiniApp\README.md" -Value "# MiniApp Practice Project"
  Get-ChildItem -Path "MiniApp" -Recurse
  ```
- **Explanation:** Demonstrates creating multiple directories and a starter file cleanly in one workflow.
- **Expected Result:** Displays `MiniApp` containing `docs`, `evidence`, `src`, and `README.md`.
