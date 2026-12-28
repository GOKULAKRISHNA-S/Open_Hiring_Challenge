# Tools Overview and Verification

Concise reference for core Windows development tools used in Week 1.

| Tool | Purpose | Verification Command |
| :--- | :--- | :--- |
| Python 3 | General programming, automation, and AI | `python --version` |
| Visual Studio Code | Source code editing, terminal, and Git integration | `code --version` |
| Git | Version control and GitHub workflows | `git --version` |
| Google Chrome | Web browsing and developer tools (`F12`) | `(Get-Item "C:\Program Files\Google\Chrome\Application\chrome.exe").VersionInfo.ProductVersion` |
| Windows PowerShell | Built-in command-line shell and scripting | `$PSVersionTable.PSVersion` |
| Jupyter Notebook (optional) | Interactive Python notebooks | `python -m jupyter --version` |

## Optional Install (Jupyter Notebook)

```powershell
python -m pip install notebook
python -m notebook
```
