import datetime

print("========================================")
print("       SNAPDRAGON AI LAB")
print("       BASELINE ASSESSMENT")
print("========================================")
print("Qualcomm | Domain 3 - Emerging Technologies")
print("Week 1 | Day 1\n")

student_name = input("Enter Student Name: ").strip()
department = input("Enter Department: ").strip()
year_of_study = input("Enter Year of Study: ").strip()

print("\nWelcome,", student_name + "!")
print("You will answer 50 multiple-choice questions across 3 sections.")
print("Enter A, B, C, or D for each question. Answers are shown at the end.\n")

sections = [
    (
        "Section 1: Computing Fundamentals",
        [
            {
                "q": "What is the primary function of the CPU?",
                "options": ["A) Store files permanently", "B) Execute instructions and perform calculations", "C) Render 3D graphics only", "D) Connect to Wi-Fi networks"],
                "ans": "B",
                "exp": "The CPU executes program instructions and handles arithmetic and logic operations."
            },
            {
                "q": "Why is a GPU widely used for AI and machine learning?",
                "options": ["A) It replaces SSD storage", "B) It runs many simple calculations in parallel", "C) It stores BIOS firmware", "D) It manages user accounts"],
                "ans": "B",
                "exp": "GPUs have many smaller cores suited for parallel matrix math used in AI and graphics."
            },
            {
                "q": "Which statement is true about RAM?",
                "options": ["A) It keeps data permanently without power", "B) It is volatile working memory for running programs", "C) It is slower than an HDD", "D) It cannot be overwritten"],
                "ans": "B",
                "exp": "RAM stores active data for fast CPU access and clears when power is turned off."
            },
            {
                "q": "What is normally stored in ROM?",
                "options": ["A) Temporary browser tabs", "B) Downloaded videos", "C) Permanent startup firmware (BIOS/UEFI)", "D) Python virtual environments"],
                "ans": "C",
                "exp": "ROM retains essential boot instructions needed to start the computer."
            },
            {
                "q": "Which advantage does an SSD have over an HDD?",
                "options": ["A) Spinning magnetic platters", "B) Faster speed with no moving parts", "C) Loses data on restart", "D) Lower durability"],
                "ans": "B",
                "exp": "SSDs use flash memory chips, making them faster and more shock-resistant than HDDs."
            },
            {
                "q": "How does a traditional HDD store data?",
                "options": ["A) Using flash memory cells", "B) Magnetically on spinning disks", "C) Inside CPU registers", "D) Inside ROM chips"],
                "ans": "B",
                "exp": "HDDs store data magnetically on spinning platters read by a mechanical arm."
            },
            {
                "q": "What is the role of the motherboard?",
                "options": ["A) Display images on screen", "B) Connect and let internal components communicate", "C) Cool the room", "D) Convert AC power to DC"],
                "ans": "B",
                "exp": "The motherboard is the main circuit board linking the CPU, RAM, storage, and peripherals."
            },
            {
                "q": "Which of the following is an operating system?",
                "options": ["A) Python", "B) Google Chrome", "C) Windows 11", "D) VS Code"],
                "ans": "C",
                "exp": "Windows 11 is system software that manages hardware and runs applications."
            },
            {
                "q": "Which item is an example of hardware?",
                "options": ["A) Web browser", "B) Text editor", "C) Motherboard", "D) Operating system"],
                "ans": "C",
                "exp": "Hardware consists of physical components such as the motherboard."
            },
            {
                "q": "Which item is an example of software?",
                "options": ["A) Keyboard", "B) Monitor", "C) Power supply", "D) Python interpreter"],
                "ans": "D",
                "exp": "Software consists of programs and instructions executed by hardware."
            },
            {
                "q": "Which of the following is an input device?",
                "options": ["A) Printer", "B) Speaker", "C) Microphone", "D) Projector"],
                "ans": "C",
                "exp": "A microphone sends audio data into the computer."
            },
            {
                "q": "Which of the following is an output device?",
                "options": ["A) Scanner", "B) Mouse", "C) Keyboard", "D) Monitor"],
                "ans": "D",
                "exp": "A monitor displays visual output processed by the computer."
            },
            {
                "q": "What is the decimal value of the binary number 1101?",
                "options": ["A) 11", "B) 12", "C) 13", "D) 14"],
                "ans": "C",
                "exp": "1101 in binary equals 8 + 4 + 0 + 1 = 13."
            },
            {
                "q": "What is an algorithm?",
                "options": ["A) A hardware cable", "B) A step-by-step procedure to solve a problem", "C) A type of computer virus", "D) A monitor setting"],
                "ans": "B",
                "exp": "An algorithm defines a clear, finite sequence of steps to reach a solution."
            },
            {
                "q": "Which of the following is a high-level programming language?",
                "options": ["A) Python", "B) HDMI", "C) NTFS", "D) USB"],
                "ans": "A",
                "exp": "Python is a readable, high-level programming language."
            },
            {
                "q": "What is the Internet?",
                "options": ["A) A single desktop computer", "B) A global network of interconnected computers", "C) A type of RAM", "D) An operating system"],
                "ans": "B",
                "exp": "The Internet links networks worldwide to exchange data."
            },
            {
                "q": "What is an IP address used for?",
                "options": ["A) Measuring screen size", "B) Identifying a device on a network", "C) Formatting an SSD", "D) Increasing CPU speed"],
                "ans": "B",
                "exp": "IP addresses route network packets to and from specific devices."
            },
            {
                "q": "Which file extension is used for Python source code?",
                "options": ["A) .txt", "B) .pdf", "C) .py", "D) .png"],
                "ans": "C",
                "exp": "Python scripts use the .py file extension."
            },
            {
                "q": "What does OS memory management do?",
                "options": ["A) Allocates RAM safely to running programs", "B) Cleans dust from fans", "C) Paints icons on screen", "D) Prints documents"],
                "ans": "A",
                "exp": "The OS gives each process its own memory space and prevents conflicts."
            },
            {
                "q": "Which cycle does a CPU follow to run instructions?",
                "options": ["A) Print-Save-Close", "B) Fetch-Decode-Execute", "C) Copy-Paste-Delete", "D) Boot-Sleep-Lock"],
                "ans": "B",
                "exp": "The CPU fetches an instruction from memory, decodes it, and executes it."
            }
        ]
    ),
    (
        "Section 2: Digital Safety",
        [
            {
                "q": "Which password is the strongest?",
                "options": ["A) password123", "B) 12345678", "C) M!9k#Rp4$tV2", "D) student2026"],
                "ans": "C",
                "exp": "Strong passwords are long and mix uppercase, lowercase, digits, and symbols."
            },
            {
                "q": "An urgent email asks you to click a link and enter your bank password immediately. What is this?",
                "options": ["A) Normal update", "B) Phishing attack", "C) Backup reminder", "D) Compiler warning"],
                "ans": "B",
                "exp": "Urgent messages asking for credentials via links are classic phishing attacks."
            },
            {
                "q": "What is malware?",
                "options": ["A) Safe system software", "B) Malicious software designed to harm or steal data", "C) A cooling fan driver", "D) A web browser bookmark"],
                "ans": "B",
                "exp": "Malware includes viruses, trojans, spyware, and ransomware."
            },
            {
                "q": "Why should you keep antivirus software enabled?",
                "options": ["A) It makes passwords unnecessary", "B) It detects and blocks malicious files", "C) It replaces backups", "D) It speeds up typing"],
                "ans": "B",
                "exp": "Antivirus scans files and activity for known threats and suspicious behavior."
            },
            {
                "q": "What does two-factor authentication (2FA) add to your login?",
                "options": ["A) A second password field with the same password", "B) A second verification step such as an OTP or app code", "C) Automatic password sharing", "D) Faster Wi-Fi"],
                "ans": "B",
                "exp": "2FA protects accounts even if a password is leaked or guessed."
            },
            {
                "q": "What does HTTPS in a browser address bar indicate?",
                "options": ["A) The website can never be a scam", "B) The connection is encrypted in transit", "C) No updates are needed", "D) It is stored on your SSD"],
                "ans": "B",
                "exp": "HTTPS encrypts traffic between your browser and the site; still check the domain name."
            },
            {
                "q": "Which information should never be posted publicly online?",
                "options": ["A) A public GitHub project link", "B) Your OTP, password, or ID number", "C) A Python tutorial summary", "D) A book title"],
                "ans": "B",
                "exp": "Sharing OTPs, passwords, or personal IDs publicly risks identity theft."
            },
            {
                "q": "Which activity is riskiest on open public Wi-Fi without a VPN?",
                "options": ["A) Reading public news", "B) Checking weather", "C) Logging into online banking", "D) Viewing a bus timetable"],
                "ans": "C",
                "exp": "Open public Wi-Fi can expose sensitive logins to interception."
            },
            {
                "q": "Where is the safest place to download development tools?",
                "options": ["A) Pop-up ads", "B) Official vendor websites", "C) Cracked software portals", "D) Unknown links in chats"],
                "ans": "B",
                "exp": "Official sources reduce the risk of tampered or malware-bundled installers."
            },
            {
                "q": "What does the 3-2-1 backup rule recommend?",
                "options": ["A) 3 copies, 2 storage types, 1 off-site copy", "B) 3 passwords, 2 laptops, 1 email", "C) 3 folders deleted weekly", "D) 1 copy on desktop only"],
                "ans": "A",
                "exp": "Multiple backups across different locations protect against loss and ransomware."
            },
            {
                "q": "A caller claims to be IT support and asks for your OTP to fix your account. What attack is this?",
                "options": ["A) Hardware fault", "B) Social engineering", "C) Power surge", "D) Disk full error"],
                "ans": "B",
                "exp": "Social engineering tricks people into giving away confidential data."
            },
            {
                "q": "You receive an unexpected invoice.zip attachment from an unknown sender. What should you do?",
                "options": ["A) Open it right away", "B) Forward it to classmates", "C) Do not open it; verify or delete it", "D) Disable antivirus and extract it"],
                "ans": "C",
                "exp": "Unexpected attachments frequently carry malware or ransomware."
            },
            {
                "q": "Why are operating system and browser updates important?",
                "options": ["A) They only change wallpapers", "B) They patch known security vulnerabilities", "C) They erase your files", "D) They remove RAM"],
                "ans": "B",
                "exp": "Updates close security flaws that attackers exploit."
            },
            {
                "q": "What should you do when stepping away from a shared lab computer?",
                "options": ["A) Leave all accounts open", "B) Lock the screen using Win + L", "C) Turn off Defender", "D) Write your password on the desk"],
                "ans": "B",
                "exp": "Locking your screen prevents unauthorized access to your session."
            },
            {
                "q": "Which practice reflects responsible internet usage?",
                "options": ["A) Respecting others' privacy and verifying sources before sharing", "B) Sharing pirated software links", "C) Ignoring copyright completely", "D) Using classmates' accounts without permission"],
                "ans": "A",
                "exp": "Responsible use protects privacy, legality, and trust online."
            }
        ]
    ),
    (
        "Section 3: Programming Fundamentals",
        [
            {
                "q": "What is the purpose of a variable in Python?",
                "options": ["A) Delete a file", "B) Store a value using a name", "C) Shut down the PC", "D) Format a USB drive"],
                "ans": "B",
                "exp": "Variables label values stored in memory for reuse and updates."
            },
            {
                "q": "What is the data type of 3.14 in Python?",
                "options": ["A) int", "B) str", "C) float", "D) bool"],
                "ans": "C",
                "exp": "Numbers with decimal points are float values in Python."
            },
            {
                "q": "Which statement correctly distinguishes 10 from '10'?",
                "options": ["A) Both are integers", "B) 10 is an int; '10' is a str", "C) 10 is a str; '10' is a float", "D) Both are booleans"],
                "ans": "B",
                "exp": "Values in quotes are strings (str), while unquoted whole numbers are integers (int)."
            },
            {
                "q": "What data type does input() always return in Python?",
                "options": ["A) int", "B) float", "C) str", "D) bool"],
                "ans": "C",
                "exp": "input() always returns text as a string (str) until converted."
            },
            {
                "q": "What is the output of print(17 % 5)?",
                "options": ["A) 3", "B) 2", "C) 3.4", "D) 22"],
                "ans": "B",
                "exp": "The modulo operator (%) returns the remainder: 17 divided by 5 leaves remainder 2."
            },
            {
                "q": "What does print(8 >= 8) display?",
                "options": ["A) True", "B) False", "C) 8", "D) Error"],
                "ans": "A",
                "exp": "8 is greater than or equal to 8, so the comparison evaluates to True."
            },
            {
                "q": "What is printed by: x = 4; if x > 5: print('A') else: print('B')?",
                "options": ["A) A", "B) B", "C) 4", "D) Nothing"],
                "ans": "B",
                "exp": "Because 4 > 5 is False, the else branch executes and prints B."
            },
            {
                "q": "How many times does for i in range(5): print(i) run?",
                "options": ["A) 4", "B) 5", "C) 6", "D) Infinite"],
                "ans": "B",
                "exp": "range(5) yields 0, 1, 2, 3, 4 — a total of 5 iterations."
            },
            {
                "q": "What happens in a while loop if its condition never becomes False?",
                "options": ["A) It runs once", "B) It creates an infinite loop", "C) It deletes the script", "D) It converts to a for loop"],
                "ans": "B",
                "exp": "A while loop keeps repeating until its condition becomes False (or break runs)."
            },
            {
                "q": "Which syntax creates a list in Python?",
                "options": ["A) (1, 2, 3)", "B) {1, 2, 3}", "C) [1, 2, 3]", "D) <1, 2, 3>"],
                "ans": "C",
                "exp": "Lists are defined using square brackets [ ]."
            },
            {
                "q": "What does print('ai'.upper()) output?",
                "options": ["A) ai", "B) Ai", "C) AI", "D) Error"],
                "ans": "C",
                "exp": "The .upper() string method converts all letters to uppercase."
            },
            {
                "q": "Given nums = [10, 20, 30, 40], what is nums[1]?",
                "options": ["A) 10", "B) 20", "C) 30", "D) 40"],
                "ans": "B",
                "exp": "Python lists are zero-indexed, so index 1 refers to the second element (20)."
            },
            {
                "q": "What does int('25') + 5 evaluate to?",
                "options": ["A) '255'", "B) 30", "C) Error", "D) 25"],
                "ans": "B",
                "exp": "int('25') converts the string to integer 25, then 25 + 5 equals 30."
            },
            {
                "q": "What is the result of True and False?",
                "options": ["A) True", "B) False", "C) None", "D) 1"],
                "ans": "B",
                "exp": "The logical and operator returns True only when both operands are True."
            },
            {
                "q": "Which expression checks if an integer n is even?",
                "options": ["A) n / 2 == 0", "B) n % 2 == 0", "C) n + 2 == 0", "D) n * 2 == 0"],
                "ans": "B",
                "exp": "Even numbers leave a remainder of 0 when divided by 2."
            }
        ]
    )
]

section_scores = []
all_user_answers = []

for section_name, questions in sections:
    print("----------------------------------------")
    print(section_name)
    print("----------------------------------------")
    score = 0
    sec_answers = []
    total_q = len(questions)

    for index in range(total_q):
        item = questions[index]
        q_num = index + 1
        print(f"\n[{section_name}] Question {q_num} of {total_q} (Progress: {q_num}/{total_q})")
        print(item["q"])
        for opt in item["options"]:
            print("  " + opt)

        choice = ""
        while choice not in ["A", "B", "C", "D"]:
            choice = input("Your answer (A/B/C/D): ").strip().upper()
            if choice not in ["A", "B", "C", "D"]:
                print("Invalid input. Please enter A, B, C, or D.")

        sec_answers.append(choice)
        if choice == item["ans"]:
            score = score + 1

    section_scores.append(score)
    all_user_answers.append(sec_answers)
    print(f"\nCompleted {section_name}.\n")

comp_score = section_scores[0]
safety_score = section_scores[1]
prog_score = section_scores[2]
total_score = comp_score + safety_score + prog_score
percentage = (total_score / 50) * 100

if percentage >= 90:
    level = "Excellent baseline"
elif percentage >= 75:
    level = "Very Good baseline"
elif percentage >= 60:
    level = "Good baseline"
elif percentage >= 40:
    level = "Developing baseline"
else:
    level = "Needs improvement"

assessment_date = datetime.date.today().isoformat()

print("========================================")
print("           ASSESSMENT RESULTS")
print("========================================")
print("Student Name:", student_name)
print("Department:", department)
print("Year:", year_of_study)
print("")
print(f"Computing Fundamentals: {comp_score}/20")
print(f"Digital Safety: {safety_score}/15")
print(f"Programming Fundamentals: {prog_score}/15")
print("")
print(f"Total Score: {total_score}/50")
print(f"Percentage: {percentage:.2f}%")
print("")
print("Performance Level:", level)
print("Date of Assessment:", assessment_date)
print("\nNote: This is a baseline assessment to measure initial readiness, not a final course grade.")

print("\n========================================")
print("             ANSWER REVIEW")
print("========================================")

for s_idx in range(len(sections)):
    section_name, questions = sections[s_idx]
    sec_answers = all_user_answers[s_idx]
    print("\n---", section_name, "---")
    for q_idx in range(len(questions)):
        item = questions[q_idx]
        selected = sec_answers[q_idx]
        correct = item["ans"]
        status = "Correct" if selected == correct else "Incorrect"
        print(f"Q{q_idx + 1}. {item['q']}")
        print(f"    Your Answer: {selected} | Correct Answer: {correct} | Status: {status}")
        print(f"    Explanation: {item['exp']}")

report = open("assessment_results.txt", "w")
report.write("SNAPDRAGON AI LAB - BASELINE ASSESSMENT REPORT\n")
report.write("Qualcomm | Domain 3 - Emerging Technologies | Week 1 Day 1\n")
report.write("========================================\n")
report.write(f"Student Name: {student_name}\n")
report.write(f"Department: {department}\n")
report.write(f"Year: {year_of_study}\n")
report.write(f"Date of Assessment: {assessment_date}\n")
report.write("----------------------------------------\n")
report.write(f"Computing Fundamentals: {comp_score}/20\n")
report.write(f"Digital Safety: {safety_score}/15\n")
report.write(f"Programming Fundamentals: {prog_score}/15\n")
report.write(f"Total Score: {total_score}/50\n")
report.write(f"Percentage: {percentage:.2f}%\n")
report.write(f"Performance Level: {level}\n")
report.write("----------------------------------------\n")
report.write("Note: Baseline result only, not a final course grade.\n")
report.close()

print("\nReport saved to assessment_results.txt")
