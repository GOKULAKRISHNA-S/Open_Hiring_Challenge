# Day 03 — Programming Fundamentals Learning Notes

**Challenge:** Challenge 66 — Odoo Make-A-Ton 9.0  
**Domain:** Domain 2 – Software Development & Cloud Technologies  
**Files:** `variables_datatypes.py`, `input_output.py`

---

## 1. Reuse Check (BlackRock Workspace)
- BlackRock Day 3 already covered basic variable declaration, `type()` inspection, simple casting, and a transaction-sum `input_output.py` without input validation.
- For Odoo, two independent scripts were created to avoid financial-domain overlap and add **input validation (`try/except ValueError`)**, a **simple calculator with division-by-zero handling**, **temperature conversion**, **rectangle area/perimeter**, and **marks percentage calculation**.

---

## 2. Core Concepts Covered

| Concept | Summary | Example in Day 3 |
| :--- | :--- | :--- |
| Variables | Named references bound to values; snake_case follows PEP 8 | `student_name`, `roll_number` |
| Data Types | `int`, `float`, `str`, `bool` | `type(cgpa).__name__` |
| Type Conversion | Explicit casting with `int()`, `float()`, `str()`, `bool()` | `int("92") -> 92` |
| Arithmetic Operators | `+`, `-`, `*`, `/` | Temperature, area, average |
| User Input | `input()` always returns `str`; validate before casting | `read_float()`, `read_marks()` |
| Output Formatting | f-strings with precision specifiers (`:.2f`) | `f"{total:.2f} / 300"` |
| Defensive Coding | Catch invalid input and block division by zero | `if b == 0: ...` |

---

## 3. Key Takeaways
1. Always validate user input before converting strings to numbers in CLI programs.
2. Separate reusable logic (e.g., `simple_calculator`) from interactive `input()` loops so functions are easier to test.
3. Explicit precision formatting (`:.2f`) keeps numerical output clean and readable.
4. Keep variable names descriptive to improve code readability without excessive comments.

---

## 4. Evidence to Capture
- Screenshot of `python variables_datatypes.py` output.
- Screenshot of an interactive run of `python input_output.py` (including an invalid input or division-by-zero test).
- Save screenshots inside `../Day-05-GitHub-Baseline-Report/evidence/`.
