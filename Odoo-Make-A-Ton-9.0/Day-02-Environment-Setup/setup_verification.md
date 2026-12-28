# Day 02 — Development Environment Setup Verification

**Challenge:** Challenge 66 — Odoo Make-A-Ton 9.0  
**Domain:** Domain 2 – Software Development & Cloud Technologies  
**Verification Date:** 2026-12-27  
**Overall Status:** Verified — Existing Windows environment is ready for Week 1 development.

---

## 1. Reuse & Policy Check
- The existing Windows development environment was inspected directly using read-only commands.
- **No tools were reinstalled.**
- **No Git configuration values were modified.**
- **No Git repository was initialized.**

---

## 2. Tool Verification Matrix

| Tool / Component | Installed Version | Verification Command | Actual Output | Status | Observations |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Operating System | Windows 11 Home Single Language (`10.0.26300`) | `(Get-CimInstance Win32_OperatingSystem).Caption + " " + (Get-CimInstance Win32_OperatingSystem).Version` | `Microsoft Windows 11 Home Single Language 10.0.26300` | ✅ Ready | Supported desktop OS for Python/Git development. |
| Python | `3.14.7` | `python --version` | `Python 3.14.7` | ✅ Ready | Accessible directly on `PATH` at `C:\Python314\python.exe`. |
| pip | `26.2.1` | `pip --version` | `pip 26.2.1 from C:\Python314\Lib\site-packages\pip (python 3.14)` | ✅ Ready | Matches active Python 3.14 interpreter. |
| Git | `2.51.0.windows.1` | `git --version` | `git version 2.51.0.windows.1` | ✅ Ready | Git for Windows installed and available in PowerShell. |
| Git `user.name` | Configured | `git config --global user.name` | `gokulakrishnascs25` | ✅ Ready | Global identity already configured; left unchanged. |
| Git `user.email` | Configured | `git config --global user.email` | `gokulakrishnas.cs25@bitsathy.ac.in` | ✅ Ready | Institutional email configured; left unchanged. |
| VS Code | `1.151.1` (x64) | `code --version` | `1.151.1` / `5333c1dd678257d8b3d71cbd683e0923ad2d3d0d` / `x64` | ✅ Ready | Installed and CLI `code` command works. |
| PowerShell | `5.1.26100.10248` | `$PSVersionTable.PSVersion.ToString()` | `5.1.26100.10248` | ✅ Ready | Default Windows shell functional. |

---

## 3. Observations & Notes
- Python 3.14.7 executes cleanly from PowerShell without requiring full interpreter paths.
- Global Git identity is already set; the local Odoo repository will be initialized and pushed to GitHub manually by the user later.
- PowerShell 5.1 does not support `&&` chaining — use `;` for sequential commands when running scripts locally.

---

## 4. Evidence to Capture
- Screenshot of terminal showing `python --version`, `pip --version`, `git --version`, and `code --version`.
- Screenshot of `git config --global --list` (or `user.name` / `user.email`).
- Save screenshots inside `../Day-05-GitHub-Baseline-Report/evidence/`.
