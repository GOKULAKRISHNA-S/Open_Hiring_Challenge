# Day 03 — Computer Fundamentals Quiz

**Total Questions:** 25 (Multiple Choice)  
**Marks:** 1 mark per question (Total: 25 marks)  
**Topics:** Hardware, Operating Systems, Memory, Storage, File Systems, and Computer Operations

---

### Question 1
Which component executes program instructions using the fetch-decode-execute cycle?
- A) HDD
- B) CPU
- C) Monitor
- D) Power supply

**Answer:** B  
**Explanation:** The CPU (Central Processing Unit) fetches, decodes, and executes instructions.

### Question 2
Which processor is optimized for massive parallel calculations such as graphics and AI?
- A) GPU
- B) ROM
- C) Keyboard controller
- D) PSU

**Answer:** A  
**Explanation:** GPUs have many smaller cores suited to running parallel math operations simultaneously.

### Question 3
What happens to data stored in RAM when a computer is turned off?
- A) It is copied to ROM automatically
- B) It is lost because RAM is volatile
- C) It stays permanently like on an SSD
- D) It converts into a PDF

**Answer:** B  
**Explanation:** RAM requires continuous electrical power to retain data.

### Question 4
Where is BIOS/UEFI startup firmware typically stored?
- A) RAM
- B) Cache
- C) ROM / flash firmware chip
- D) Keyboard

**Answer:** C  
**Explanation:** ROM is non-volatile memory that keeps essential startup code even with power off.

### Question 5
Which storage device has **no moving parts**?
- A) HDD
- B) SSD
- C) Floppy disk
- D) Tape reel

**Answer:** B  
**Explanation:** SSDs store data in flash memory chips with no mechanical platters or arms.

### Question 6
Why is an HDD generally cheaper per gigabyte than an SSD?
- A) It uses spinning magnetic platters mature in mass production
- B) It is faster than RAM
- C) It has no casing
- D) It runs without electricity

**Answer:** A  
**Explanation:** Magnetic platter technology costs less per GB, though it is slower and more fragile than flash storage.

### Question 7
Which component acts as the main circuit board linking the CPU, RAM, storage, and peripherals?
- A) Cooling fan
- B) Motherboard
- C) Printer
- D) Wi-Fi router

**Answer:** B  
**Explanation:** The motherboard contains slots, buses, and chipsets that connect all internal parts.

### Question 8
What is the main job of a computer's Power Supply Unit (PSU)?
- A) Display web pages
- B) Convert wall AC power into safe, regulated DC power
- C) Store files permanently
- D) Check spelling in code

**Answer:** B  
**Explanation:** Internal electronics need stable low-voltage DC power from the PSU or laptop adapter.

### Question 9
Which of the following is strictly an **input** device?
- A) Projector
- B) Speaker
- C) Scanner
- D) Monitor

**Answer:** C  
**Explanation:** A scanner digitizes physical documents and sends them into the computer.

### Question 10
Which component helps prevent CPU **thermal throttling**?
- A) Heat sink and cooling fan
- B) HDD platter
- C) Power button
- D) HDMI cable

**Answer:** A  
**Explanation:** Cooling systems remove excess heat so processors maintain safe temperatures and speeds.

### Question 11
What is the role of a Network Interface Card (NIC) or Wi-Fi adapter?
- A) Increase RAM capacity
- B) Connect the computer to a local network or the internet
- C) Print PDF documents
- D) Compile Python scripts

**Answer:** B  
**Explanation:** A NIC translates data packets to Ethernet electrical signals or Wi-Fi radio signals.

### Question 12
Which software layer sits directly between hardware and user applications?
- A) Operating System
- B) Text editor
- C) Browser extension
- D) Image viewer

**Answer:** A  
**Explanation:** The OS manages hardware resources and exposes services to applications.

### Question 13
Which operating system is open-source and widely used on cloud servers and AI labs?
- A) Linux
- B) Windows 95
- C) DOS
- D) BIOS

**Answer:** A  
**Explanation:** Linux powers most cloud infrastructure, servers, and embedded development platforms.

### Question 14
What is the **kernel** of an operating system?
- A) The desktop wallpaper engine
- B) The core component that manages CPU, RAM, and hardware directly
- C) A Python package manager
- D) A type of SSD

**Answer:** B  
**Explanation:** The kernel stays in memory and handles privileged operations between software and hardware.

### Question 15
Which Windows tool lets you view running processes and live CPU/RAM usage?
- A) Notepad
- B) Task Manager (`Ctrl + Shift + Esc`)
- C) Paint
- D) Calculator

**Answer:** B  
**Explanation:** Task Manager displays active processes, memory consumption, disk activity, and performance graphs.

### Question 16
What is the purpose of a **device driver**?
- A) Help the OS communicate with a specific hardware component
- B) Increase monitor size physically
- C) Store browser bookmarks
- D) Replace the motherboard

**Answer:** A  
**Explanation:** Drivers translate generic OS commands into instructions tailored for a specific GPU, Wi-Fi chip, or printer.

### Question 17
During **system booting**, what does **POST** stand for?
- A) Power-On Self-Test
- B) Program Output Storage Table
- C) Python Operating System Tool
- D) Private Online Security Test

**Answer:** A  
**Explanation:** POST checks essential hardware (RAM, storage, keyboard) before loading the OS.

### Question 18
Which type of user interface uses text commands like `Get-ChildItem` or `ls`?
- A) GUI
- B) CLI (Command-Line Interface)
- C) BIOS screen
- D) Touchpad

**Answer:** B  
**Explanation:** A CLI accepts typed commands inside a shell such as PowerShell or Bash.

### Question 19
Which file extension indicates a Python source code file?
- A) `.txt`
- B) `.py`
- C) `.png`
- D) `.pdf`

**Answer:** B  
**Explanation:** Python source scripts use the `.py` extension.

### Question 20
What is an **absolute path**?
- A) A filename with no extension
- B) A full path starting from the root/drive (e.g., `C:\Users\gokul\file.txt`)
- C) A path starting from the current folder only
- D) A deleted file in the Recycle Bin

**Answer:** B  
**Explanation:** An absolute path uniquely locates a file regardless of your current working directory.

### Question 21
In file paths, what does `..` represent?
- A) The current folder
- B) The parent folder (one level up)
- C) A hidden virus
- D) The Recycle Bin

**Answer:** B  
**Explanation:** `.` refers to the current directory, while `..` moves one level up to the parent directory.

### Question 22
Which basic file permission allows a user to open and view a file **without** editing it?
- A) Read (`R`)
- B) Write (`W`)
- C) Execute (`X`)
- D) Delete (`D`)

**Answer:** A  
**Explanation:** Read permission grants viewing access only; Write allows changes.

### Question 23
In Python, which file mode opens a file for **appending** new text at the end without erasing existing content?
- A) `"r"`
- B) `"w"`
- C) `"a"`
- D) `"x"`

**Answer:** C  
**Explanation:** Mode `"a"` appends to the end of the file, whereas `"w"` overwrites existing content.

### Question 24
What happens when you open an existing file with `open("notes.txt", "w")`?
- A) It appends to the end safely
- B) It overwrites the existing contents
- C) It reads the file only
- D) It renames the file

**Answer:** B  
**Explanation:** Write mode (`"w"`) truncates (clears) the file before writing new data.

### Question 25
Why is it good practice to call `file.close()` after writing to a file?
- A) It deletes the file
- B) It flushes buffered data to disk and frees system resources
- C) It converts the file into a ZIP archive
- D) It speeds up Wi-Fi

**Answer:** B  
**Explanation:** Closing a file ensures all written bytes are saved properly and releases the OS file handle.
