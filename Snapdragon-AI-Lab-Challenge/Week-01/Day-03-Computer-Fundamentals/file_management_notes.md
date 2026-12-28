# Day 03 — File Management Notes

## 1. Files and Folders
- A **file** is a named unit of stored data (code, text, image, document, audio, etc.).
- A **folder (directory)** is a container used to group related files and other subfolders neatly.
- *Example:* `Snapdragon-AI-Lab-Challenge\Week-01\Day-03-Computer-Fundamentals\hardware_notes.md`

---

## 2. File Extensions
A **file extension** is the short suffix after the last dot (`.`) in a filename. It tells the operating system what type of data the file holds and which program should open it.

| Extension | File Type | Typical Program |
| :--- | :--- | :--- |
| `.txt` | Plain text | Notepad, VS Code |
| `.md` | Markdown document | VS Code, GitHub |
| `.py` | Python source code | Python, VS Code |
| `.png`, `.jpg` | Image files | Photos app, Paint |
| `.pdf` | Portable Document Format | Browser, PDF viewer |
| `.zip` | Compressed archive | File Explorer |

> **Tip:** In Windows File Explorer, enable **View → Show → File name extensions** so you can always see real extensions.

---

## 3. Absolute Paths vs. Relative Paths
- **Absolute Path:** The full address of a file starting from the drive/root.
  - *Example:* `C:\Users\gokul\Documents\OPEN HIRING CHALLENGE\Snapdragon-AI-Lab-Challenge\README.md`
- **Relative Path:** The path starting from your **current working directory**.
  - *Example (when inside `Week-01`):* `.\Day-03-Computer-Fundamentals\hardware_notes.md`
  - Special shortcuts: `.` means *current folder*, `..` means *parent folder*.

---

## 4. File Permissions
Permissions control **who** can access a file and **what** they can do with it:
- **Read (`R`):** View/open file contents.
- **Write (`W`):** Edit or modify file contents.
- **Execute (`X`):** Run a program or script.
- On Windows, right-click any file → **Properties** → **Security** tab to view user/group permissions.

---

## 5. File Organization Best Practices
- Group work by **challenge → week → day** (just like this repository).
- Use clear, descriptive names without random titles like `final_final2.txt`.
- Avoid spaces or special symbols in code filenames where possible; use underscores (`_`) or hyphens (`-`).
- Keep evidence screenshots inside a dedicated `evidence/` folder.

---

## 6. Basic File Operations
| Operation | What It Does | Windows Shortcut / Command |
| :--- | :--- | :--- |
| **Copy** | Duplicates the file while keeping the original | `Ctrl + C`, then `Ctrl + V` |
| **Move (Cut)** | Transfers the file to a new location | `Ctrl + X`, then `Ctrl + V` |
| **Rename** | Changes the file name without changing its content | `F2` |
| **Delete** | Sends file to Recycle Bin (or removes permanently with `Shift + Delete`) | `Delete` |

---

## 7. Common File Types You Will Use
- **Text files (`.txt`):** Simple unformatted notes and program outputs (used in `file_management_exercise.py`).
- **Python files (`.py`):** Plain-text source code executed by Python (`python filename.py`).
- **Image files (`.png`, `.jpg`):** Screenshots and visual evidence (`evidence/`).
- **PDF files (`.pdf`):** Read-only formatted reports, manuals, and challenge guidelines.
