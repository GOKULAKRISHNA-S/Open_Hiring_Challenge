# Odoo Make-A-Ton 9.0 — Week 1 Learning Report

**Challenge:** Challenge 66 — Odoo Hiring Hackathons / Make-A-Ton 9.0  
**Organizer:** Odoo  
**Domain:** Domain 2 – Software Development & Cloud Technologies  
**Reporting Period:** Week 1 (Days 1–5)  
**Date Prepared:** 2026-12-27

---

## 1. Week 1 Objectives
1. Establish a baseline across foundational Python programming and logical reasoning.
2. Verify that the local Windows development environment (Python, pip, Git, VS Code, PowerShell) is ready.
3. Practice core Python fundamentals: variables, data types, type conversion, operators, user input, validation, and output formatting.
4. Implement and test five conditional-statement and loop exercises covering normal and edge cases.
5. Prepare a clean, independent, GitHub-ready workspace with structured documentation and evidence guidance.

---

## 2. Day-Wise Activities

| Day | Activity | Deliverables | Actual Status |
| :--- | :--- | :--- | :--- |
| Day 01 | Baseline Assessment | `programming_assessment.py` (8 Qs), `logic_assessment.py` (5 Qs), `assessment_results.md` | Executed & verified |
| Day 02 | Environment Setup | `setup_verification.md`, `environment_details.md` | Verified read-only |
| Day 03 | Programming Fundamentals | `variables_datatypes.py`, `input_output.py`, `learning_notes.md` | Executed & verified |
| Day 04 | Conditionals & Loops | `exercise_01.py`–`exercise_05.py`, `reflection.md` | 20/20 tests passed |
| Day 05 | GitHub & Baseline Report | `README.md`, `baseline_results.md`, `learning_report.md`, `evidence/README.md` | Local setup ready; GitHub push & screenshots pending manual step |

---

## 3. Tools & Technologies Used
- **Language / Runtime:** Python `3.14.7` (`C:\Python314\python.exe`)
- **Package Manager:** pip `26.2.1`
- **Editor / IDE:** Visual Studio Code `1.151.1` (x64)
- **Version Control:** Git `2.51.0.windows.1` *(global identity verified; repo not yet initialized)*
- **Shell / OS:** Windows PowerShell `5.1.26100.10248` on Windows 11 Home Single Language (`10.0.26300`)
- **Documentation:** Markdown

---

## 4. Programming Concepts Learned
- Core data types (`int`, `float`, `str`, `bool`), explicit type casting, and PEP 8 naming.
- Arithmetic, comparison, and logical operators.
- Defensive CLI programming with `try/except ValueError` and explicit domain checks (e.g., division by zero, negative factorials, century leap years).
- Loops (`for`, `while`), `range()`, and `math.isqrt()` prime-checking optimization.
- Modular code organization using typed helper functions separated from interactive prompts.
- Structured documentation and edge-case testing.

---

## 5. Assessment & Five Exercise Results
- **Day 01 Programming Assessment:** All 8/8 reference implementations executed successfully (see `baseline_results.md`).
- **Day 01 Logic Assessment:** All 5/5 reasoning problems executed with expected outputs (`48`, `No`, `6 hours`, `37`, `6 comparisons`).
- **Day 04 Five Exercises:**
  1. `exercise_01.py` (Positive / Negative / Zero) — 4/4 test cases passed.
  2. `exercise_02.py` (Leap Year Checker) — 5/5 test cases passed.
  3. `exercise_03.py` (Factorial Calculator) — 4/4 test cases passed.
  4. `exercise_04.py` (Multiplication Table Generator) — 2/2 test cases passed *(enhanced from prior BlackRock concept)*.
  5. `exercise_05.py` (Prime Number Checker) — 5/5 test cases passed *(enhanced from prior BlackRock concept)*.

---

## 6. Evidence References
- Detailed test logs and exact CLI outputs are recorded in:
  - `../Day-01-Baseline-Assessment/assessment_results.md`
  - `../Day-02-Environment-Setup/setup_verification.md`
  - `../Day-04-Conditionals-Loops/reflection.md`
  - `./baseline_results.md`
- Visual screenshot organization and checklist are documented in `./evidence/README.md`.
- Note: **No fake screenshots** are included. Existing screenshots in the separate `BlackRock-Engineering-Challenge` workspace remain untouched and are only referenced as prior general environment/concept proof where relevant.

---

## 7. Learning Outcomes
- Verified a working local Python and Git toolchain without altering existing configuration.
- Built clean, independent, modular Week 1 Python scripts with proper validation.
- Maintained transparent academic documentation distinguishing verified execution from closed-book baseline scoring.

---

## 8. Challenges Faced & Areas for Improvement
- **Challenge:** Prior baseline exercises relied on reference solutions, making independent problem-solving fluency the primary gap to close.
- **Challenge:** Handling boundary cases (`1900` vs `2000` leap year, `0!`, `n <= 1` primes, division by zero) required explicit validation logic.
- **Challenge:** PowerShell 5.1 does not support `&&` command chaining; `;` is required instead.
- **Areas for Improvement:** Timed independent coding practice, automated unit testing (`pytest`), recursion, and structured Git branching/commit workflows.

---

## 9. Next-Week (Week 2) Learning Goals
1. Initialize the GitHub repository, commit Week 1 deliverables, and practice clean commit history.
2. Deepen proficiency in Python data structures (`list`, `tuple`, `dict`, `set`) and file I/O.
3. Introduce automated unit testing with `pytest`.
4. Begin exploring Odoo / web & cloud fundamentals aligned with Domain 2.
