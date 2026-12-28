# Day 03 — Operating System Notes

## 1. What Is an Operating System (OS)?
An **operating system** is the core system software that sits between computer **hardware** and **user applications**. It manages hardware resources, runs programs safely, and gives users a convenient way to interact with the computer.

*Windows example:* When you open VS Code or Chrome, Windows manages memory, CPU time, keyboard input, and disk saving behind the scenes.

---

## 2. Common Operating Systems: Windows, Linux, and macOS
| OS | Developer | Where It Is Commonly Used | Key Trait |
| :--- | :--- | :--- | :--- |
| **Windows** | Microsoft | Personal laptops, college labs, offices, gaming | Broad software support and familiar desktop UI |
| **Linux** | Open-source community | Cloud servers, AI labs, embedded systems, developers | Free, customizable, strong command-line tools |
| **macOS** | Apple | MacBook and iMac computers | Polished UI tightly integrated with Apple hardware |

---

## 3. Core OS Components & Responsibilities

### Kernel
- The **core** part of the OS that stays in memory while the computer runs.
- Communicates directly with the CPU, RAM, and hardware devices.
- *Windows example:* The Windows NT kernel (`ntoskrnl.exe`).

### Process Management
- Starts, pauses, schedules, and closes running programs (**processes**).
- Lets you multitask smoothly (e.g., browser + VS Code + music player).
- *Windows example:* Open **Task Manager** (`Ctrl + Shift + Esc`) → **Processes** tab to see active apps and CPU usage.

### Memory Management
- Gives each running app its own slice of **RAM** and prevents apps from overwriting each other's data.
- Moves idle data temporarily to disk (paging/virtual memory) when RAM gets full.
- *Windows example:* Task Manager → **Performance** → **Memory**.

### File Management
- Organizes data into files and folders on drives (e.g., `C:\`, `D:\`) using file systems such as **NTFS** on Windows.
- Tracks file names, sizes, timestamps, locations, and access permissions.
- *Windows example:* **File Explorer** (`Win + E`).

### Device Management
- Coordinates input/output devices (keyboard, printer, webcam, USB drive) so multiple apps can share them without conflicts.
- *Windows example:* **Device Manager** (`Win + X` → **Device Manager**).

### User Interface (UI)
- Allows humans to interact with the OS in two main ways:
  - **GUI (Graphical User Interface):** Windows, icons, menus, mouse clicks (e.g., File Explorer, Settings).
  - **CLI (Command-Line Interface):** Text commands typed into a terminal (e.g., Windows PowerShell, Command Prompt).

### System Booting
The step-by-step process of starting a computer:
1. Power button pressed → power supply feeds the motherboard.
2. CPU reads **BIOS/UEFI** firmware from **ROM**.
3. Hardware check (**POST** — Power-On Self-Test) verifies RAM, keyboard, and storage.
4. Bootloader finds the OS on the SSD/HDD and loads the **kernel** into RAM.
5. Services start and the **Windows login screen** appears.

### Drivers
- Small specialized programs that teach the OS how to communicate with specific hardware (GPU, Wi-Fi card, printer, audio chip).
- Without the proper driver, hardware may not work or may run slowly.
- *Windows example:* Updating GPU or Wi-Fi drivers via **Windows Update** or **Device Manager**.
