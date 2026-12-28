Get-Location

New-Item -Path ".\SnapdragonPractice" -ItemType Directory -Force | Out-Null

$noteFile = ".\SnapdragonPractice\practice_notes.txt"
New-Item -Path $noteFile -ItemType File -Force | Out-Null
Set-Content -Path $noteFile -Value "Snapdragon AI Lab Challenge 2026"
Add-Content -Path $noteFile -Value "Week 1 - Day 4: PowerShell Practice"
Add-Content -Path $noteFile -Value ("Date: " + (Get-Date))

Get-Content -Path $noteFile

New-Item -Path ".\SnapdragonPractice\BackupNotes" -ItemType Directory -Force | Out-Null
Copy-Item -Path $noteFile -Destination ".\SnapdragonPractice\BackupNotes\practice_notes_copy.txt" -Force

Get-ChildItem -Path ".\SnapdragonPractice" -Recurse
