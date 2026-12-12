# Task 7 – Write Good Coding Prompts

A complete, beginner-friendly internship project demonstrating how structured AI coding prompts dramatically improve code quality, correctness, error handling, readability, and test coverage.

---

## Project Overview

When working with AI coding assistants, **vague prompts produce vague, buggy code**. This project presents **10 practical coding prompt patterns**—complete with weak **BEFORE** prompts, improved **AFTER** prompts, clear explanations, and working Python examples—backed by a real **Student Marks Calculator** application (`demo.py`) and a 20-case unit test suite (`test_demo.py`).

## Internship Task Objective

> "Write a guide with 10 prompt patterns for coding (give context, show examples, ask for tests, ask for explanations, limit scope). Show a before and after for each."

All project deliverables are organized cleanly:
- [`CODING_PROMPT_GUIDE.md`](./CODING_PROMPT_GUIDE.md) — Full guide covering all 10 patterns with purpose, benefits, BEFORE/AFTER prompts, explanations, Python code, and expected outputs.
- [`prompt_examples.md`](./prompt_examples.md) — Copy-and-paste templates and filled examples for all 10 prompt patterns.
- [`demo.py`](./demo.py) — Working Python demonstration application (Student Marks Calculator).
- [`test_demo.py`](./test_demo.py) — Unit tests covering normal cases, edge cases, and invalid inputs.
- [`.gitignore`](./.gitignore) — Standard Python ignore rules.

---

## All 10 Coding Prompt Patterns (Before & After Summary)

For full Python examples and expected outputs for every pattern, see [`CODING_PROMPT_GUIDE.md`](./CODING_PROMPT_GUIDE.md).

### 1. Give Context
- **BEFORE:** `Write a function to calculate student marks.`
- **AFTER:** `I am building a beginner-friendly Student Marks Calculator in Python 3.14 using only the standard library. Write calculate_average(marks) that validates marks are between 0 and 100, raises ValueError on empty/out-of-range inputs and TypeError on non-numbers (including booleans), and returns a float rounded to 2 decimal places.`
- **Why Better:** Prevents the AI from guessing the language, ignoring validation, or importing unneeded packages.

### 2. Show Examples
- **BEFORE:** `Write a function that evaluates a student and formats the result nicely.`
- **AFTER:** `Write evaluate_student(name, marks) where a student passes only if every mark >= 40.0. Example 1: evaluate_student("  Aarav  ", [92, 88, 95, 91]) -> {"name": "Aarav", "subjects": 4, "total": 366.0, "average": 91.5, "grade": "A+", "passed": True}. Example 2: evaluate_student("Rohan", [65, 35, 72, 60]) -> passed: False because 35 < 40.`
- **Why Better:** Input/output examples define exact dictionary keys, rounding, whitespace trimming, and tricky pass/fail logic.

### 3. Ask for Tests
- **BEFORE:** `Write some tests for demo.py.`
- **AFTER:** `Write unittest tests in test_demo.py for validate_marks, calculate_average, assign_grade, evaluate_student, and summarize_class covering: (1) normal int/float marks, (2) boundary cases (100, 90, 89.99, 40, 39.99, 0, single failed subject), and (3) invalid inputs ([], -1, 100.1, "90", True, "   ").`
- **Why Better:** Guarantees boundary values and invalid inputs are tested alongside normal cases.

### 4. Ask for Explanations
- **BEFORE:** `Explain this code.`
- **AFTER:** `I am a Python beginner. Explain summarize_class(students) in demo.py step by step: (1) expected input format, (2) list comprehension, (3) max(..., key=lambda r: r["average"]), and (4) why empty lists are checked first, using a 2-student walkthrough.`
- **Why Better:** Produces beginner-level explanations focused on the exact parts you want to learn.

### 5. Limit Scope
- **BEFORE:** `Update demo.py to reject booleans in marks.`
- **AFTER:** `In demo.py, update ONLY validate_marks and assign_grade so booleans (True/False) raise TypeError. Do NOT rename functions, change parameters, or modify summarize_class, format_student_report, or run_demo.`
- **Why Better:** Stops the AI from rewriting unrelated working code or breaking existing tests.

### 6. Debugging Prompt
- **BEFORE:** `My student marks function has a bug. Fix it.`
- **AFTER:** `Debug evaluate_student: passing ("Rohan", [65, 35, 72, 60]) returns passed: True instead of False (average 58.0 >= 40, but one mark is 35 < 40), and ("Kiran", []) crashes with ZeroDivisionError instead of raising ValueError. Explain the root cause and give the minimal fix.`
- **Why Better:** Giving code + exact failing input + actual vs expected behavior leads straight to the root cause.

### 7. Code Improvement Prompt
- **BEFORE:** `Make this code better.`
- **AFTER:** `Refactor check(m) for readability WITHOUT changing return values or exceptions: replace magic numbers (0, 100, 40) with named constants, split into validate_marks, calculate_average, and assign_grade, and add type hints and docstrings.`
- **Why Better:** Targets specific code quality improvements without breaking functionality.

### 8. Documentation Prompt
- **BEFORE:** `Write a README for my project.`
- **AFTER:** `Write a beginner-friendly "How to Run" and "Function Reference" section for README.md based ONLY on demo.py and test_demo.py, using exact terminal commands and documenting only existing functions without inventing CLI flags.`
- **Why Better:** Ensures accurate documentation grounded in real code.

### 9. Code Review Prompt
- **BEFORE:** `Review my code.`
- **AFTER:** `Act as a Senior Python Developer reviewing demo.py. Check for: (1) bugs/edge cases (booleans, empty lists, blank names), (2) security issues (unsafe eval/input), and (3) duplicate logic. Group findings by High/Medium/Low severity with short fixes.`
- **Why Better:** Delivers structured, actionable feedback instead of generic praise.

### 10. Step-by-Step Implementation Prompt
- **BEFORE:** `Build a complete Student Marks Calculator app with validation, grades, summary, demo, and unit tests.`
- **AFTER:** `Build demo.py and test_demo.py in 4 steps (1: validation & average, 2: grading & student evaluation, 3: class summary & demo, 4: unittest suite). Complete ONLY Step 1 first and show 3 quick checks before moving to Step 2.`
- **Why Better:** Breaks complexity into verifiable milestones so every layer is clean and tested.

---

## Practical Demonstration (`demo.py` & `test_demo.py`)

The Student Marks Calculator in [`demo.py`](./demo.py) puts these prompt patterns into practice:

1. **Understanding Requirements:** Pattern 1 (Context) and Pattern 2 (Examples) clearly defined the grading scale (`A+` to `F`), rounding to 2 decimals, and the rule that all subjects must be `>= 40.0` to pass.
2. **Generating Modular Code:** Pattern 10 (Step-by-Step) separated `demo.py` into small, focused functions: `validate_marks`, `calculate_average`, `assign_grade`, `evaluate_student`, `summarize_class`, `format_student_report`, and `run_demo`.
3. **Handling Invalid Inputs:** Pattern 5 (Limit Scope) and Pattern 9 (Code Review) caught Python's `isinstance(True, int) == True` trap and ensured empty lists, negative marks, marks `> 100`, strings, and blank student names raise clear `TypeError` / `ValueError` exceptions.
4. **Identifying Errors:** Pattern 6 (Debugging) caught two classic beginner bugs—`ZeroDivisionError` on empty marks and passing a student based only on overall average when one subject was `35`.
5. **Writing Unit Tests:** Pattern 3 (Ask for Tests) produced 20 tests in [`test_demo.py`](./test_demo.py) covering normal, boundary, and invalid inputs.
6. **Improving Readability:** Pattern 7 (Code Improvement) and Pattern 8 (Documentation) added named constants (`PASS_THRESHOLD`, `MIN_MARK`, `MAX_MARK`), type hints, and clear docstrings.

---

## Technologies Used

- **Python 3.14** (standard library only: `typing`, `unittest`)
- **Markdown** (structured documentation and prompt templates)
- **Git & GitHub** (version control and clean repository workflow)

---

## What I Learned

1. **Clarity beats length:** Providing exact context, constraints, and 2–3 input/output examples saves multiple rounds of fixing AI mistakes.
2. **Edge cases must be asked for explicitly:** Unless prompted for boundaries (`0`, `40`, `100`, `True`, `""`), AI often handles only basic happy-path inputs.
3. **Scope control protects working code:** Telling the AI what *not* to modify is just as important as telling it what to add.
4. **Testing proves correctness:** Pairing every prompt-generated feature with `unittest` cases turns AI output into trustworthy software.

---

## How to Run the Example

### 1. Clone the repository
```bash
git clone https://github.com/dharinendra2005/Task7-Good-Coding-Prompts.git
cd Task7-Good-Coding-Prompts
```

### 2. Run the demonstration application
```bash
python demo.py
```

**Observed Output:**
```text
========================================================================
TASK 7 DEMO: STUDENT MARKS CALCULATOR
========================================================================

1. Student Reports:
------------------------------------------------------------------------
Aarav        | Subjects: 4 | Total: 366.00 | Avg:  91.50% | Grade: A+ | Status: PASS
Priya        | Subjects: 4 | Total: 318.00 | Avg:  79.50% | Grade: B  | Status: PASS
Rohan        | Subjects: 4 | Total: 232.00 | Avg:  58.00% | Grade: D  | Status: FAIL
Meera        | Subjects: 4 | Total: 160.00 | Avg:  40.00% | Grade: E  | Status: PASS

2. Class Summary:
------------------------------------------------------------------------
Total Students : 4
Passed         : 3
Failed         : 1
Class Average  : 67.25%
Top Performer  : Aarav (91.50%)

3. Invalid Input Handling Examples:
------------------------------------------------------------------------
[Handled] Empty marks list           -> ValueError: marks list cannot be empty.
[Handled] Out-of-range mark (>100)   -> ValueError: Invalid mark at index 1 (105): marks must be between 0.0 and 100.0.
[Handled] Negative mark (<0)         -> ValueError: Invalid mark at index 0 (-5): marks must be between 0.0 and 100.0.
[Handled] Non-numeric mark           -> TypeError: Invalid mark at index 1: expected a number, got str.
[Handled] Blank student name         -> ValueError: Student name must be a non-empty string.
========================================================================
```

### 3. Run all unit tests
```bash
python -m unittest -v test_demo.py
```

**Observed Test Summary:**
```text
Ran 20 tests in 0.002s

OK
```
