# Day 04 — Command Line & PowerShell Quiz

**Total Questions:** 25 (Multiple Choice)  
**Marks:** 1 mark per question (Total: 25 marks)  
**Instructions:** Choose the best option **before** checking each answer.

---

### Question 1
What is the main difference between a GUI and a CLI?
- A) A GUI uses text commands; a CLI uses icons
- B) A CLI uses typed text commands; a GUI uses windows, icons, and mouse clicks
- C) A CLI only works without a monitor
- D) There is no difference

**Answer:** B  
**Explanation:** Command-Line Interfaces rely on text input, whereas Graphical User Interfaces rely on visual elements.

### Question 2
Which PowerShell cmdlet returns the path of your current working directory?
- A) `Get-Date`
- B) `Get-Location`
- C) `Get-Content`
- D) `Clear-Host`

**Answer:** B  
**Explanation:** `Get-Location` (alias: `pwd`) prints the active directory path.

### Question 3
Which PowerShell aliases are equivalent to `Get-ChildItem`?
- A) `ls` and `dir`
- B) `cd` and `pwd`
- C) `echo` and `cls`
- D) `mkdir` and `rm`

**Answer:** A  
**Explanation:** Both `ls` and `dir` map to `Get-ChildItem` in Windows PowerShell.

### Question 4
What does `cd ..` do?
- A) Deletes the current folder
- B) Moves up one level to the parent folder
- C) Creates two new folders
- D) Lists hidden files

**Answer:** B  
**Explanation:** `..` always represents the parent directory.

### Question 5
Which command creates a new directory named `Labs`?
- A) `mkdir Labs`
- B) `Get-Content Labs`
- C) `Rename-Item Labs`
- D) `Clear-Host Labs`

**Answer:** A  
**Explanation:** `mkdir` creates a folder; `New-Item -ItemType Directory` does the same.

### Question 6
How do you create an empty **file** (not a folder) using `New-Item`?
- A) `New-Item -Path "a.txt" -ItemType File`
- B) `New-Item -Path "a.txt" -ItemType Directory`
- C) `New-Item -Delete "a.txt"`
- D) `New-Item -Read "a.txt"`

**Answer:** A  
**Explanation:** `-ItemType File` specifies that a file should be created.

### Question 7
What is the purpose of `echo "Hello"` in PowerShell?
- A) Delete a file named Hello
- B) Print `"Hello"` as output
- C) Rename the current folder to Hello
- D) Check the CPU temperature

**Answer:** B  
**Explanation:** `echo` is an alias for `Write-Output`.

### Question 8
Which cmdlet displays the contents of a text file in PowerShell?
- A) `Get-Content`
- B) `Set-Content`
- C) `Add-Content`
- D) `Copy-Item`

**Answer:** A  
**Explanation:** `Get-Content` reads and prints file lines.

### Question 9
What is the key difference between `Set-Content` and `Add-Content`?
- A) `Set-Content` overwrites the file; `Add-Content` appends to the end
- B) `Add-Content` deletes the file
- C) `Set-Content` only reads files
- D) They behave identically

**Answer:** A  
**Explanation:** Use `Add-Content` whenever you want to keep existing lines intact.

### Question 10
Which cmdlet duplicates a file while keeping the original?
- A) `Move-Item`
- B) `Copy-Item`
- C) `Remove-Item`
- D) `Rename-Item`

**Answer:** B  
**Explanation:** `Copy-Item` leaves the source file untouched and writes a duplicate.

### Question 11
Which cmdlet transfers a file to a new folder and removes it from the original location?
- A) `Copy-Item`
- B) `Move-Item`
- C) `Get-Content`
- D) `Get-Date`

**Answer:** B  
**Explanation:** `Move-Item` relocates files or directories.

### Question 12
Which cmdlet renames `old.txt` to `new.txt`?
- A) `Rename-Item "old.txt" "new.txt"`
- B) `Get-Content "old.txt" "new.txt"`
- C) `echo "old.txt" "new.txt"`
- D) `Clear-Host "old.txt"`

**Answer:** A  
**Explanation:** `Rename-Item` updates the name using `-Path` and `-NewName`.

### Question 13
Why must you be extra careful when using `Remove-Item`?
- A) It moves files to the Recycle Bin for 90 days
- B) It deletes files directly without sending them to the Recycle Bin
- C) It restarts Windows automatically
- D) It changes your Git password

**Answer:** B  
**Explanation:** Always double-check the exact path before running `Remove-Item`.

### Question 14
Which command clears the PowerShell terminal screen?
- A) `Clear-Host`
- B) `Get-Location`
- C) `Set-Content`
- D) `mkdir`

**Answer:** A  
**Explanation:** `Clear-Host` (or `cls`) wipes visible output from the console window.

### Question 15
What does `Get-Date` display?
- A) Hard disk size
- B) Current system date and time
- C) Python version
- D) Wi-Fi password

**Answer:** B  
**Explanation:** Useful for timestamps in logs and reports.

### Question 16
Which cmdlet displays detailed OS and hardware properties in PowerShell?
- A) `Get-ComputerInfo`
- B) `New-Item`
- C) `echo`
- D) `cd`

**Answer:** A  
**Explanation:** `Get-ComputerInfo` queries system details; `-Property` filters the fields shown.

### Question 17
Which command verifies your installed Python version?
- A) `python --version`
- B) `Get-Python`
- C) `python --delete`
- D) `dir python`

**Answer:** A  
**Explanation:** Prints `Python 3.x.x` if Python is properly added to `PATH`.

### Question 18
Which command verifies your installed Git version?
- A) `git --version`
- B) `git --date`
- C) `Get-Git`
- D) `cd git`

**Answer:** A  
**Explanation:** Prints `git version 2.xx.x.windows.1`.

### Question 19
What does the `-Recurse` parameter do with `Get-ChildItem`?
- A) Deletes all files automatically
- B) Searches inside all nested subfolders as well
- C) Only prints the first line of a file
- D) Clears the screen

**Answer:** B  
**Explanation:** `-Recurse` walks through subdirectories beneath the target path.

### Question 20
What pattern do standard PowerShell cmdlet names follow?
- A) `Noun-Verb` (e.g., `Item-New`)
- B) `Verb-Noun` (e.g., `New-Item`, `Get-Content`)
- C) `All lowercase` only
- D) `Random symbols`

**Answer:** B  
**Explanation:** PowerShell's consistent `Verb-Noun` naming makes commands easier to guess and read.

### Question 21
What does `-Filter "*.py"` do in `Get-ChildItem -Filter "*.py"`?
- A) Deletes Python files
- B) Lists only files ending in `.py`
- C) Runs every Python script
- D) Renames files to `.py`

**Answer:** B  
**Explanation:** `*` is a wildcard matching any characters before `.py`.

### Question 22
What does a single dot `.` mean in a file path like `.\notes.txt`?
- A) The parent folder
- B) The current working directory
- C) The Windows root drive
- D) A deleted file

**Answer:** B  
**Explanation:** `.` refers to the directory you are currently inside.

### Question 23
In **Windows PowerShell 5.1**, which separator runs two commands one after the other on the same line?
- A) `;` (semicolon)
- B) `&&` (not supported in PS 5.1)
- C) `,` (comma)
- D) `@`

**Answer:** A  
**Explanation:** PowerShell 5.1 uses `;` to separate statements on a single line.

### Question 24
Which flag forces `New-Item` to succeed cleanly when creating a nested directory structure that may already exist?
- A) `-Force`
- B) `-Delete`
- C) `-Stop`
- D) `-Empty`

**Answer:** A  
**Explanation:** `-Force` prevents errors if the directory already exists and creates missing parent directories.

### Question 25
Why should beginners test destructive commands inside a practice folder like `SnapdragonPractice`?
- A) To slow down the computer
- B) To avoid accidentally deleting or overwriting important project or OS files
- C) Because PowerShell refuses to run outside `SnapdragonPractice`
- D) To make Git faster

**Answer:** B  
**Explanation:** Practicing inside an isolated folder keeps mistakes harmless and easy to reset.
