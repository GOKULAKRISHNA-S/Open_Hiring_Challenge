# Day 04 — Conditionals & Loops Reflection

**Challenge:** Challenge 66 — Odoo Make-A-Ton 9.0  
**Domain:** Domain 2 – Software Development & Cloud Technologies  
**Exercises:** `exercise_01.py` through `exercise_05.py`  
**Status:** Verified (all normal, edge, and invalid-input tests passed)

---

## 1. Exercise Summary & BlackRock Overlap

| File | Exercise | Origin | Status |
| :--- | :--- | :--- | :--- |
| `exercise_01.py` | Positive, Negative, or Zero | New for Odoo | Verified |
| `exercise_02.py` | Leap Year Checker | New for Odoo | Verified |
| `exercise_03.py` | Factorial Calculator | New for Odoo | Verified |
| `exercise_04.py` | Multiplication Table Generator | Enhanced from BlackRock concept (`04_multiplication_table.py`) | Verified |
| `exercise_05.py` | Prime Number Checker | Enhanced from BlackRock concept (`05_prime_number.py`) | Verified |

---

## 2. Actual Execution Test Results

| Exercise | Input | Actual Output | Result |
| :--- | :--- | :--- | :--- |
| `exercise_01.py` | `12` | `Result: 12 is Positive.` | Pass |
| `exercise_01.py` | `-7.5` | `Result: -7.5 is Negative.` | Pass |
| `exercise_01.py` | `0` | `Result: 0 is Zero.` | Pass |
| `exercise_01.py` | `abc` | `Invalid input. Please enter a valid integer or decimal number.` | Pass |
| `exercise_02.py` | `2024` | `Result: 2024 is a Leap Year.` | Pass |
| `exercise_02.py` | `1900` | `Result: 1900 is NOT a Leap Year.` | Pass |
| `exercise_02.py` | `2000` | `Result: 2000 is a Leap Year.` | Pass |
| `exercise_02.py` | `-5` | `Invalid input: Year must be a positive integer.` | Pass |
| `exercise_02.py` | `xyz` | `Invalid input: Please enter a valid whole year.` | Pass |
| `exercise_03.py` | `0` | `Result: 0! = 1` | Pass |
| `exercise_03.py` | `5` | `Result: 5! = 120` | Pass |
| `exercise_03.py` | `-3` | `Invalid input: Factorial is not defined for negative integers.` | Pass |
| `exercise_03.py` | `hi` | `Invalid input: Please enter a valid integer.` | Pass |
| `exercise_04.py` | `7`, limit `5` | `7 x 1 = 7` … `7 x 5 = 35` | Pass |
| `exercise_04.py` | `4`, limit `0` | `Invalid input: Table range must be a positive integer.` | Pass |
| `exercise_05.py` | `17` | `Result: 17 is a Prime Number.` | Pass |
| `exercise_05.py` | `1` | `Result: 1 is NOT a Prime Number.` | Pass |
| `exercise_05.py` | `2` | `Result: 2 is a Prime Number.` | Pass |
| `exercise_05.py` | `25` | `Result: 25 is NOT a Prime Number.` | Pass |
| `exercise_05.py` | `nine` | `Invalid input. Please enter a valid integer.` | Pass |

---

## 3. Concepts Learned
- Multi-branch conditionals (`if`/`elif`/`else`) and compound Boolean expressions (`and`, `or`, `!=`).
- Iterative accumulation using `for` loops and `range()`.
- Prime checking optimization using `math.isqrt(n)` and stepping by `2` over odd divisors.
- Raising and catching `ValueError` to cleanly separate domain validation from CLI prompts.

## 4. Problems Encountered & How They Were Solved
- **Century leap years (`1900` vs `2000`):** Naive `year % 4 == 0` misclassifies `1900`. Fixed by enforcing `(year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)`.
- **Edge cases in factorial and prime checks:** Handled `0! = 1`, negative factorials, and `n <= 1` / `n == 2` explicitly before entering loops.
- **Unvalidated user input:** Wrapped conversions in `try/except ValueError` so invalid entries print clear guidance instead of crashing with tracebacks.

## 5. What Improved
- Moved from flat top-level scripts to modular functions (`classify_number`, `is_leap_year`, `calculate_factorial`, `generate_table`, `is_prime`).
- Consistently verified normal, boundary, and invalid-input cases.

## 6. Further Learning Goals
- Write automated `pytest` unit tests instead of manual CLI piping.
- Practice recursion and compare iterative vs. recursive factorial implementations.
- Apply conditionals and loops to real-world data structures (dicts, nested lists, JSON).
