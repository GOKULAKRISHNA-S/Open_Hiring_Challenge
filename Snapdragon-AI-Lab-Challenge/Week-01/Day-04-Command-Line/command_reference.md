# Day 04 — Windows PowerShell Command Reference

This reference explains **21 essential Windows PowerShell commands** with syntax, examples, expected outputs, and practical uses.

> **Safety Rule:** Always practice `Remove-Item`, `Move-Item`, and `Set-Content` inside a temporary practice folder (like `SnapdragonPractice`), never on Windows system folders.

---

### 1. `pwd` (Print Working Directory)
- **Meaning:** Alias for `Get-Location`; prints your current folder path.
- **Syntax:** `pwd`
- **Example:** `pwd`
- **Expected Output:** `C:\Users\gokul\Documents\...`
- **Practical Use:** Confirm where you are before creating or deleting files.

### 2. `Get-Location`
- **Meaning:** Full PowerShell cmdlet returning the current working directory.
- **Syntax:** `Get-Location`
- **Example:** `Get-Location`
- **Expected Output:** Table showing `Path` header and current folder path.
- **Practical Use:** Same role as `pwd`, preferred in readable `.ps1` scripts.

### 3. `ls`
- **Meaning:** Alias for `Get-ChildItem`; lists files and folders in the current directory.
- **Syntax:** `ls [path]`
- **Example:** `ls`
- **Expected Output:** Columns showing `Mode`, `LastWriteTime`, `Length`, and `Name`.
- **Practical Use:** Quickly check what files exist inside a folder.

### 4. `dir`
- **Meaning:** Classic Windows alias for `Get-ChildItem`; lists directory contents.
- **Syntax:** `dir [path]`
- **Example:** `dir`
- **Expected Output:** Same table as `ls` / `Get-ChildItem`.
- **Practical Use:** Familiar shortcut for Windows Command Prompt users.

### 5. `Get-ChildItem`
- **Meaning:** Full PowerShell cmdlet to list items inside a directory (supports `-Recurse` and `-Filter`).
- **Syntax:** `Get-ChildItem [-Path <path>] [-Filter <pattern>] [-Recurse]`
- **Example:** `Get-ChildItem -Filter "*.md"`
- **Expected Output:** Only `.md` files in the current folder.
- **Practical Use:** Searching and inspecting project folders cleanly.

### 6. `cd` (Change Directory)
- **Meaning:** Alias for `Set-Location`; moves you into another folder.
- **Syntax:** `cd <folder_path>`
- **Example:** `cd SnapdragonPractice` (or `cd ..` to go up one level)
- **Expected Output:** Prompt updates to the new directory path.
- **Practical Use:** Navigating between project folders.

### 7. `mkdir`
- **Meaning:** Shortcut for creating a new directory (folder).
- **Syntax:** `mkdir <folder_name>`
- **Example:** `mkdir PracticeNotes`
- **Expected Output:** Displays the newly created folder entry.
- **Practical Use:** Setting up project folders quickly.

### 8. `New-Item`
- **Meaning:** Creates a new file or folder depending on `-ItemType`.
- **Syntax:** `New-Item -Path <name> -ItemType <File|Directory>`
- **Example:** `New-Item -Path "notes.txt" -ItemType File`
- **Expected Output:** Shows the newly created empty `notes.txt`.
- **Practical Use:** Reliable way to create files or nested folders in scripts.

### 9. `echo`
- **Meaning:** Alias for `Write-Output`; prints text to the terminal (or redirects it).
- **Syntax:** `echo "<text>"`
- **Example:** `echo "Hello PowerShell"`
- **Expected Output:** `Hello PowerShell`
- **Practical Use:** Displaying status messages in terminals and scripts.

### 10. `Get-Content`
- **Meaning:** Reads and displays the contents of a text file.
- **Syntax:** `Get-Content -Path <file>`
- **Example:** `Get-Content notes.txt`
- **Expected Output:** Prints every line stored inside `notes.txt`.
- **Practical Use:** Inspecting logs, notes, or scripts without opening an editor.

### 11. `Set-Content`
- **Meaning:** Writes text into a file (**creates** the file or **overwrites** existing content).
- **Syntax:** `Set-Content -Path <file> -Value "<text>"`
- **Example:** `Set-Content notes.txt "Day 4 PowerShell Notes"`
- **Expected Output:** Silent success; `notes.txt` now contains that line.
- **Practical Use:** Initializing a file with fresh text.

### 12. `Add-Content`
- **Meaning:** Appends new text to the **end** of a file without erasing existing lines.
- **Syntax:** `Add-Content -Path <file> -Value "<text>"`
- **Example:** `Add-Content notes.txt "Practised Get-Content today."`
- **Expected Output:** Silent success; new line is added at the bottom of `notes.txt`.
- **Practical Use:** Adding new log entries safely.

### 13. `Copy-Item`
- **Meaning:** Copies a file or folder to another location.
- **Syntax:** `Copy-Item -Path <source> -Destination <target>`
- **Example:** `Copy-Item notes.txt notes_backup.txt`
- **Expected Output:** Silent success; both original and backup exist.
- **Practical Use:** Making safe backup copies before editing.

### 14. `Move-Item`
- **Meaning:** Moves a file or folder to a new location (removes it from the old place).
- **Syntax:** `Move-Item -Path <source> -Destination <target>`
- **Example:** `Move-Item notes_backup.txt .\Backup\`
- **Expected Output:** File disappears from current folder and appears in `Backup\`.
- **Practical Use:** Reorganizing project files into folders.

### 15. `Rename-Item`
- **Meaning:** Changes the name of an existing file or folder.
- **Syntax:** `Rename-Item -Path <old_name> -NewName <new_name>`
- **Example:** `Rename-Item notes.txt day04_notes.txt`
- **Expected Output:** Silent success; file is now named `day04_notes.txt`.
- **Practical Use:** Fixing typos or applying clean naming conventions.

### 16. `Remove-Item`
- **Meaning:** Deletes a file or folder (**bypasses the Recycle Bin—use carefully!**).
- **Syntax:** `Remove-Item -Path <target>`
- **Example:** `Remove-Item temp_test.txt`
- **Expected Output:** Silent success; `temp_test.txt` is removed.
- **Practical Use:** Cleaning up temporary test files inside practice folders only.

### 17. `Clear-Host`
- **Meaning:** Clears all text currently visible on the terminal screen (alias: `cls`).
- **Syntax:** `Clear-Host`
- **Example:** `Clear-Host`
- **Expected Output:** Clean blank terminal screen with prompt at the top.
- **Practical Use:** Keeping the screen tidy before taking screenshots.

### 18. `Get-Date`
- **Meaning:** Displays the current system date and time.
- **Syntax:** `Get-Date`
- **Example:** `Get-Date`
- **Expected Output:** e.g., `Monday, December 28, 2026 4:00:00 PM`
- **Practical Use:** Checking timestamps for logs and reports.

### 19. `Get-ComputerInfo`
- **Meaning:** Prints detailed Windows OS, processor, and hardware information.
- **Syntax:** `Get-ComputerInfo [-Property <names>]`
- **Example:** `Get-ComputerInfo -Property OsName, OsVersion, CsTotalPhysicalMemory`
- **Expected Output:** Key/value summary of OS and RAM.
- **Practical Use:** Inspecting system specifications directly from PowerShell.

### 20. `python --version`
- **Meaning:** Shows the installed Python interpreter version on your `PATH`.
- **Syntax:** `python --version`
- **Example:** `python --version`
- **Expected Output:** `Python 3.x.x`
- **Practical Use:** Confirming Python is ready before running `.py` scripts.

### 21. `git --version`
- **Meaning:** Shows the installed Git version on your `PATH`.
- **Syntax:** `git --version`
- **Example:** `git --version`
- **Expected Output:** `git version 2.xx.x.windows.1`
- **Practical Use:** Verifying Git is installed before using version control.
