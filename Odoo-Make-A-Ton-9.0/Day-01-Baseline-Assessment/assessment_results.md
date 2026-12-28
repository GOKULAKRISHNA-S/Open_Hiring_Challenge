# Day 01 — Baseline Assessment Results

**Challenge:** Challenge 66 — Odoo Make-A-Ton 9.0  
**Domain:** Domain 2 – Software Development & Cloud Technologies  
**Assessment Scripts:** `programming_assessment.py`, `logic_assessment.py`  
**Status:** Verified with reference implementations *(see note on scoring below)*

---

## 1. Context & Reuse Assessment (BlackRock Workspace)

Prior to creating these assessments, the existing workspace at `BlackRock-Engineering-Challenge/Week-01/Day-01-Baseline-Assessment/` was inspected (without modification).

| Existing BlackRock Item | Topics Covered | Reused for Odoo? | Reason |
| :--- | :--- | :--- | :--- |
| `python_assessment.py` (5 Qs) | Swap, largest of 3, vowel count, list sum, prime check | Partially adapted (concepts) | Odoo requires additional coverage of operators, functions, and structured problem-solving. |
| `logic_assessment.py` (5 Qs) | Geometric sequence, syllogism, direction, odd one out, work-time | Not duplicated directly | Created an independent Odoo set covering binary search/algorithmic thinking and `n² + 1` sequence reasoning. |
| `data_literacy_assessment.py` (5 Qs) | Financial transaction analysis | Not reused | Specific to BlackRock's AI & Data Intelligence domain, outside Odoo Day 1 scope. |

> **Academic Integrity Note:** As documented in BlackRock's `baseline_summary.md`, prior baseline exercises were completed with reference solutions rather than as a timed, closed-book exam. Accordingly, **no artificial percentage score is fabricated here**. This document records verified execution coverage and identified skill gaps.

---

## 2. Programming Assessment Coverage (`programming_assessment.py`)

| Q# | Topic | Task Summary | Execution Status |
| :--- | :--- | :--- | :--- |
| Q1 | Variables & Data Types | Declare `str`, `int`, `float`, `bool` and inspect runtime types | Verified (see Day 5 summary) |
| Q2 | Operators | Arithmetic, comparison, and logical operators on `a=15, b=4` | Verified |
| Q3 | Conditional Statements | Classify numeric score (`0–100`) with range validation | Verified |
| Q4 | Loops | Sum all even numbers from `1` to `10` | Verified |
| Q5 | Functions | Reusable Celsius-to-Fahrenheit conversion function | Verified |
| Q6 | Strings | Vowel count, non-space character count, string reversal | Verified |
| Q7 | Lists | Manual sum (without `sum()`), min, max, and average | Verified |
| Q8 | Basic Problem-Solving | Generate first `n` Fibonacci terms | Verified |

---

## 3. Logical Reasoning Assessment Coverage (`logic_assessment.py`)

| Q# | Category | Problem Summary | Computed Result |
| :--- | :--- | :--- | :--- |
| Q1 | Number Pattern | Geometric doubling (`3, 6, 12, 24, ?`) | `48` |
| Q2 | Logical Deduction | Syllogism evaluation on Python bugs | `No` |
| Q3 | Mathematical Reasoning | Parallel work-rate calculation (3 modules, 4 h each, 2 devs) | `6 hours` |
| Q4 | Sequence Problem | `n² + 1` sequence (`2, 5, 10, 17, 26, ?`) | `37` |
| Q5 | Algorithmic Thinking | Worst-case binary search comparisons for `n = 32` | `6 comparisons` |

---

## 4. Self-Assessment Observations

### Strengths
- Comfortable declaring variables, using core data types, and formatting output with f-strings.
- Able to apply `if`/`elif`/`else` branching and `for` loops to small, well-defined problems.
- Familiar with basic string iteration and manual list accumulation.

### Areas Requiring Improvement
- Solving unseen programming and logic problems **independently** before consulting reference solutions.
- Strengthening input validation and edge-case testing habits.
- Building fluency with modular functions, time complexity intuition, and problem decomposition.
- Expanding beyond single-script exercises into structured debugging and automated testing.

---

## 5. Evidence to Capture
- Terminal screenshot showing `python programming_assessment.py` output.
- Terminal screenshot showing `python logic_assessment.py` output.
- Place screenshots inside `../Day-05-GitHub-Baseline-Report/evidence/`.
