# Coding Prompt Guide: 10 Patterns for Writing Better AI Coding Prompts

A beginner-friendly, practical guide showing how clear, structured prompts turn vague AI guesses into reliable, tested, production-ready Python code.

All practical Python examples in this guide connect directly to our Student Marks Calculator in [`demo.py`](./demo.py) and its test suite in [`test_demo.py`](./test_demo.py).

---

## Table of Contents

1. [Pattern 1: Give Context](#pattern-1-give-context)
2. [Pattern 2: Show Examples](#pattern-2-show-examples)
3. [Pattern 3: Ask for Tests](#pattern-3-ask-for-tests)
4. [Pattern 4: Ask for Explanations](#pattern-4-ask-for-explanations)
5. [Pattern 5: Limit Scope](#pattern-5-limit-scope)
6. [Pattern 6: Debugging Prompt](#pattern-6-debugging-prompt)
7. [Pattern 7: Code Improvement Prompt](#pattern-7-code-improvement-prompt)
8. [Pattern 8: Documentation Prompt](#pattern-8-documentation-prompt)
9. [Pattern 9: Code Review Prompt](#pattern-9-code-review-prompt)
10. [Pattern 10: Step-by-Step Implementation Prompt](#pattern-10-step-by-step-implementation-prompt)

---

## Pattern 1: Give Context

### Pattern Name
**Give Context** (Background, Language, Environment, and Constraints)

### Purpose
Tell the AI what project you are building, which programming language and version you use, what libraries are allowed, and what rules the code must follow.

### Why It Is Useful
Without context, AI guesses everything—it might write JavaScript instead of Python, use third-party libraries you do not have installed, or ignore your input rules. Giving context narrows the solution to fit your exact project on the first try.

### Weak BEFORE Prompt
```text
Write a function to calculate student marks.
```

### Improved AFTER Prompt
```text
I am building a beginner-friendly Student Marks Calculator CLI project in Python 3.14 using only the Python standard library.

Write a function `calculate_average(marks)` that:
- Accepts a list or tuple of numeric marks between 0 and 100.
- Validates the input first and raises `ValueError` for empty lists or out-of-range marks, and `TypeError` for non-numeric items (including booleans).
- Returns the average rounded to 2 decimal places as a float.
- Includes type hints and a concise docstring.
```

### Explanation of the Improvement
- **Language & constraints:** Specifies Python 3.14 and standard library only.
- **Exact function signature:** Names `calculate_average(marks)` so it fits right into `demo.py`.
- **Clear error rules:** Defines `ValueError` vs `TypeError` instead of letting invalid data fail silently.
- **Output format:** Specifies rounding to 2 decimal places.

### Practical Python Example
```python
from typing import List, Union

Number = Union[int, float]
MIN_MARK = 0.0
MAX_MARK = 100.0


def validate_marks(marks: List[Number]) -> List[float]:
    if not isinstance(marks, (list, tuple)):
        raise TypeError("marks must be a list or tuple of numbers.")
    if len(marks) == 0:
        raise ValueError("marks list cannot be empty.")

    validated: List[float] = []
    for index, mark in enumerate(marks):
        if isinstance(mark, bool) or not isinstance(mark, (int, float)):
            raise TypeError(
                f"Invalid mark at index {index}: expected a number, got {type(mark).__name__}."
            )
        if mark < MIN_MARK or mark > MAX_MARK:
            raise ValueError(
                f"Invalid mark at index {index} ({mark}): marks must be between {MIN_MARK} and {MAX_MARK}."
            )
        validated.append(float(mark))
    return validated


def calculate_average(marks: List[Number]) -> float:
    """Return the arithmetic mean of validated marks rounded to 2 decimal places."""
    valid_marks = validate_marks(marks)
    return round(sum(valid_marks) / len(valid_marks), 2)
```

### Expected Result
- `calculate_average([80, 81, 80])` returns `80.33`.
- `calculate_average([])` raises `ValueError: marks list cannot be empty.`.
- `calculate_average([True, 85])` raises `TypeError: Invalid mark at index 0: expected a number, got bool.`.

---

## Pattern 2: Show Examples

### Pattern Name
**Show Examples** (Input/Output Few-Shot Prompting)

### Purpose
Provide concrete input-to-output examples so the AI understands exact formatting, rounding, boundary rules, and edge cases without ambiguity.

### Why It Is Useful
Words like "assign a grade" or "format a student report" can be interpreted in dozens of ways. Two or three input/output examples act like a blueprint—the AI immediately sees the exact keys, types, thresholds, and string layout you expect.

### Weak BEFORE Prompt
```text
Write a function that evaluates a student and formats the result nicely.
```

### Improved AFTER Prompt
```text
Write a Python function `evaluate_student(name, marks)` for our Student Marks Calculator and a helper `format_student_report(report)`.

Rules:
- A student passes ONLY if every subject mark is >= 40.0 (even if the average is >= 40).
- Grade scale: >=90 A+, >=80 A, >=70 B, >=60 C, >=50 D, >=40 E, <40 F.

Examples:
1. Input: evaluate_student("  Aarav  ", [92, 88, 95, 91])
   Output:
   {"name": "Aarav", "subjects": 4, "total": 366.0, "average": 91.5, "grade": "A+", "passed": True}

2. Input: evaluate_student("Rohan", [65, 35, 72, 60])
   Output:
   {"name": "Rohan", "subjects": 4, "total": 232.0, "average": 58.0, "grade": "D", "passed": False}

3. Output of format_student_report(report) for Aarav:
   "Aarav        | Subjects: 4 | Total: 366.00 | Avg:  91.50% | Grade: A+ | Status: PASS"
```

### Explanation of the Improvement
- **Exact dictionary structure:** Shows the 6 keys (`name`, `subjects`, `total`, `average`, `grade`, `passed`) and their types.
- **Tricky business rule made crystal clear:** Rohan's example shows an average of `58.0` (`D`) still gets `passed: False` because `35 < 40`.
- **Whitespace & alignment demonstrated:** Shows `.strip()` on `"  Aarav  "` and exact column widths in `format_student_report`.

### Practical Python Example
```python
def evaluate_student(name: str, marks: list) -> dict:
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Student name must be a non-empty string.")

    valid_marks = validate_marks(marks)
    total = round(sum(valid_marks), 2)
    average = round(total / len(valid_marks), 2)
    grade = assign_grade(average)
    passed = all(mark >= 40.0 for mark in valid_marks)

    return {
        "name": name.strip(),
        "subjects": len(valid_marks),
        "total": total,
        "average": average,
        "grade": grade,
        "passed": passed,
    }
```

### Expected Result
Running `evaluate_student("Rohan", [65, 35, 72, 60])` returns `passed: False` with `grade: "D"`, and `format_student_report(...)` prints:
```text
Aarav        | Subjects: 4 | Total: 366.00 | Avg:  91.50% | Grade: A+ | Status: PASS
```

---

## Pattern 3: Ask for Tests

### Pattern Name
**Ask for Tests** (Unit Tests, Boundary Cases, and Invalid Inputs)

### Purpose
Explicitly ask the AI to generate automated unit tests covering normal behavior, boundary values, and invalid inputs.

### Why It Is Useful
Beginners often test only the "happy path" (normal numbers). Asking for tests forces the AI—and your code—to handle edge cases like empty lists, `0`, `40`, `100`, booleans, and wrong types before bugs reach users.

### Weak BEFORE Prompt
```text
Write some tests for demo.py.
```

### Improved AFTER Prompt
```text
Write unit tests in `test_demo.py` using Python's built-in `unittest` module for `validate_marks`, `calculate_average`, `assign_grade`, and `evaluate_student` in `demo.py`.

Include test cases for:
1. Normal cases: integer and float marks, tuple input, passing student report.
2. Boundary/edge cases: single subject `[40]`, grade cutoffs (`100`, `90`, `89.99`, `40`, `39.99`, `0`), student with average >= 40 but one subject at `35`.
3. Invalid inputs: empty list `[]`, negative mark `-1`, mark > `100`, string `"90"`, boolean `True`, and blank name `"   "`.

Use `unittest.TestCase`, `assertEqual`, and `assertRaises`. Do not use pytest.
```

### Explanation of the Improvement
- **Framework specified:** Requests built-in `unittest` instead of `pytest`.
- **Three clear test categories:** Normal, boundary/edge, and invalid inputs.
- **Specific tricky cases listed:** Mentions `89.99`, `39.99`, and `True` (because in Python `isinstance(True, int)` is `True`!).

### Practical Python Example
```python
import unittest
from demo import assign_grade, validate_marks


class TestBoundaryAndInvalidCases(unittest.TestCase):
    def test_grade_boundaries(self):
        self.assertEqual(assign_grade(90), "A+")
        self.assertEqual(assign_grade(89.99), "A")
        self.assertEqual(assign_grade(40), "E")
        self.assertEqual(assign_grade(39.99), "F")

    def test_boolean_mark_raises_type_error(self):
        with self.assertRaises(TypeError):
            validate_marks([True, 85])

    def test_empty_marks_raises_value_error(self):
        with self.assertRaises(ValueError):
            validate_marks([])
```

### Expected Result
Running `python -m unittest -v test_demo.py` executes all 20 tests across normal, edge, and invalid cases and reports:
```text
Ran 20 tests in 0.002s

OK
```

---

## Pattern 4: Ask for Explanations

### Pattern Name
**Ask for Explanations** (Step-by-Step Beginner Walkthrough)

### Purpose
Ask the AI to explain *how* and *why* the code works in simple language, line by line or block by block.

### Why It Is Useful
Copying code you do not understand leads to problems during code reviews or interviews. Asking for explanations turns the AI into a tutor that builds your real Python skills while you work.

### Weak BEFORE Prompt
```text
Explain this code.
```

### Improved AFTER Prompt
```text
I am a Python beginner. Explain how `summarize_class(students)` in `demo.py` works step by step.

Please cover:
1. What input structure `students` expects.
2. How the list comprehension calls `evaluate_student` for each student.
3. How `max(reports, key=lambda r: r["average"])` picks the top student.
4. Why `if not isinstance(students, list) or len(students) == 0:` is checked at the start.
5. Keep the explanation simple with a small 2-student walkthrough example.
```

### Explanation of the Improvement
- **Target audience stated:** Tells the AI "I am a Python beginner" so it avoids heavy jargon.
- **Specific focus points:** Asks about `lambda`, list comprehensions, and the guard clause.
- **Concrete walkthrough requested:** Ensures abstract concepts are shown with real numbers.

### Practical Python Example
```python
def summarize_class(students: list) -> dict:
    if not isinstance(students, list) or len(students) == 0:
        raise ValueError("students must be a non-empty list.")

    reports = [evaluate_student(s["name"], s["marks"]) for s in students]
    class_average = round(sum(r["average"] for r in reports) / len(reports), 2)
    top_student = max(reports, key=lambda r: r["average"])
    passed_count = sum(1 for r in reports if r["passed"])

    return {
        "total_students": len(reports),
        "passed_count": passed_count,
        "failed_count": len(reports) - passed_count,
        "class_average": class_average,
        "top_student": top_student["name"],
        "top_average": top_student["average"],
        "reports": reports,
    }
```

### Expected Result
The AI gives a clear 5-step beginner explanation:
1. Guard check prevents division by zero (`len(reports) == 0`).
2. List comprehension builds one report dictionary per student.
3. `sum(...) / len(reports)` computes the class mean rounded to 2 decimals.
4. `max(..., key=lambda r: r["average"])` compares students by their `"average"` field instead of trying to compare dictionaries directly.
5. `sum(1 for r in reports if r["passed"])` counts passing students cleanly.

---

## Pattern 5: Limit Scope

### Pattern Name
**Limit Scope** (Specify What to Change and What NOT to Touch)

### Purpose
Prevent the AI from rewriting unrelated files, renaming existing functions, or changing working behavior when you only want one small update.

### Why It Is Useful
AI assistants love to "improve" extra things you did not ask for—renaming functions, breaking your tests, or reformatting whole files. Limiting scope keeps changes safe, small, and easy to review.

### Weak BEFORE Prompt
```text
Update demo.py to reject booleans in marks.
```

### Improved AFTER Prompt
```text
In `demo.py`, update ONLY the `validate_marks` and `assign_grade` functions so that boolean values (`True` / `False`) raise a `TypeError`.

Constraints (DO NOT change):
- Do NOT rename any function or change existing function parameters.
- Do NOT change the return type or error messages for lists, empty lists, or out-of-range numbers.
- Do NOT modify `summarize_class`, `format_student_report`, or `run_demo`.
- Keep all existing passing tests in `test_demo.py` working without modifying them.
```

### Explanation of the Improvement
- **Exact target:** Names only `validate_marks` and `assign_grade`.
- **Explicit negative constraints:** Lists what must NOT change (`summarize_class`, signatures, existing behavior).
- **Regression safety:** Requires existing tests to keep passing.

### Practical Python Example
```python
# Before: isinstance(True, (int, float)) is True in Python!
# if not isinstance(mark, (int, float)): ...

# After (minimal scoped fix inside validate_marks and assign_grade):
if isinstance(mark, bool) or not isinstance(mark, (int, float)):
    raise TypeError(
        f"Invalid mark at index {index}: expected a number, got {type(mark).__name__}."
    )
```

### Expected Result
Only the two type checks change. `evaluate_student`, `summarize_class`, and `run_demo` remain untouched, and `validate_marks([True, 85])` now raises `TypeError` instead of treating `True` as `1.0`.

---

## Pattern 6: Debugging Prompt

### Pattern Name
**Debugging Prompt** (Code + Exact Error + Input + Expected vs Actual Behavior)

### Purpose
Provide the exact buggy code, the failing input, the full error traceback (or wrong output), and what you expected to happen.

### Why It Is Useful
Saying "my code doesn't work" forces the AI to guess what failed. Giving the exact input, traceback, and expected result lets the AI pinpoint the root cause immediately.

### Weak BEFORE Prompt
```text
My student marks function has a bug. Fix it.
```

### Improved AFTER Prompt
```text
Help me debug this bug in `evaluate_student`:

Code:
```python
def evaluate_student(name, marks):
    average = sum(marks) / len(marks)
    passed = average >= 40
    return {"name": name, "average": average, "passed": passed}
```

Failing Input:
`evaluate_student("Rohan", [65, 35, 72, 60])`

Actual Output:
`{"name": "Rohan", "average": 58.0, "passed": True}`

Expected Output:
`{"name": "Rohan", "average": 58.0, "passed": False}` (because Rohan scored 35 in one subject, which is below the pass threshold of 40).

Also, calling `evaluate_student("Kiran", [])` crashes with `ZeroDivisionError: division by zero` instead of raising `ValueError`.

Explain the root causes and provide the minimal fix.
```

### Explanation of the Improvement
- **Reproducible input provided:** Exact call `[65, 35, 72, 60]` and `[]`.
- **Actual vs Expected:** Clearly highlights why `True` is wrong (`58.0 >= 40` checked the average instead of every subject).
- **Exact exception included:** Mentions `ZeroDivisionError: division by zero`.

### Practical Python Example
```python
PASS_THRESHOLD = 40.0


def evaluate_student(name: str, marks: list) -> dict:
    valid_marks = validate_marks(marks)  # Prevents ZeroDivisionError on []
    total = round(sum(valid_marks), 2)
    average = round(total / len(valid_marks), 2)
    passed = all(mark >= PASS_THRESHOLD for mark in valid_marks)
    return {
        "name": name.strip(),
        "subjects": len(valid_marks),
        "total": total,
        "average": average,
        "grade": assign_grade(average),
        "passed": passed,
    }
```

### Expected Result
- `evaluate_student("Rohan", [65, 35, 72, 60])` returns `"passed": False`.
- `evaluate_student("Kiran", [])` raises `ValueError: marks list cannot be empty.` instead of `ZeroDivisionError`.

---

## Pattern 7: Code Improvement Prompt

### Pattern Name
**Code Improvement Prompt** (Refactor Readability Without Changing Behavior)

### Purpose
Ask the AI to make working code cleaner, easier to read, and less repetitive while keeping its exact behavior and outputs identical.

### Why It Is Useful
Beginners often write duplicated checks or magic numbers (`40`, `100`, long `if/else` chains). Improving readability makes code much easier to maintain and pass code reviews—without breaking existing features.

### Weak BEFORE Prompt
```text
Make this code better.
```

### Improved AFTER Prompt
```text
Refactor the following Python code for readability and maintainability WITHOUT changing any external behavior, return values, or raised exceptions:

```python
def check(m):
    if len(m) == 0:
        raise ValueError("empty")
    for x in m:
        if x < 0 or x > 100:
            raise ValueError("bad")
    a = sum(m) / len(m)
    if a >= 90:
        g = "A+"
    elif a >= 80:
        g = "A"
    elif a >= 70:
        g = "B"
    elif a >= 60:
        g = "C"
    elif a >= 50:
        g = "D"
    elif a >= 40:
        g = "E"
    else:
        g = "F"
    return round(a, 2), g
```

Improvements to apply:
- Use descriptive function and variable names.
- Replace magic numbers (`0`, `100`, `40`) with named constants.
- Split validation, average calculation, and grade assignment into small single-purpose functions.
- Add type hints and docstrings.
```

### Explanation of the Improvement
- **Preserves behavior:** Explicitly states not to change return values or exception types.
- **Concrete quality goals:** Names constants, descriptive identifiers, small functions, type hints, and docstrings—instead of vague "make it better".

### Practical Python Example
```python
PASS_THRESHOLD = 40.0
MIN_MARK = 0.0
MAX_MARK = 100.0


def assign_grade(average: float) -> str:
    """Assign a letter grade based on a validated average score (0-100)."""
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    if average >= PASS_THRESHOLD:
        return "E"
    return "F"
```

### Expected Result
Code is split into clean, reusable helpers (`validate_marks`, `calculate_average`, `assign_grade`) with clear constants (`PASS_THRESHOLD`, `MIN_MARK`, `MAX_MARK`) and readable early returns, while producing identical grades and averages.

---

## Pattern 8: Documentation Prompt

### Pattern Name
**Documentation Prompt** (Clear Docstrings, README Sections, and Usage Commands)

### Purpose
Generate accurate, beginner-friendly docstrings, usage examples, and README documentation based directly on actual code and verified outputs.

### Why It Is Useful
Good code with poor documentation is hard for reviewers and teammates to run or evaluate. A structured documentation prompt produces clear instructions without inventing fake features or commands.

### Weak BEFORE Prompt
```text
Write a README for my project.
```

### Improved AFTER Prompt
```text
Write a beginner-friendly "How to Run" and "Function Reference" section for `README.md` based ONLY on `demo.py` and `test_demo.py`.

Requirements:
- Target audience: internship reviewers and Python beginners.
- Include exact terminal commands to run `demo.py` and `test_demo.py` on Windows/macOS/Linux.
- Document only the functions that exist in `demo.py` (`validate_marks`, `calculate_average`, `assign_grade`, `evaluate_student`, `summarize_class`, `format_student_report`, `run_demo`).
- Do not invent CLI flags, config files, or external dependencies that do not exist.
```

### Explanation of the Improvement
- **Grounded in real files:** Instructs the AI to document only functions that actually exist in `demo.py`.
- **Prevents hallucinated features:** Forbids inventing non-existent CLI flags or packages.
- **Clear audience:** Tailored for internship reviewers and beginners.

### Practical Python Example
```python
def calculate_average(marks: List[Number]) -> float:
    """Return the arithmetic mean of validated marks rounded to 2 decimal places."""
    valid_marks = validate_marks(marks)
    return round(sum(valid_marks) / len(valid_marks), 2)
```
Paired with verified CLI commands:
```bash
python demo.py
python -m unittest -v test_demo.py
```

### Expected Result
Clean, accurate documentation that matches `demo.py` word-for-word, allowing any reviewer to clone the repository and run the demo and tests in under 30 seconds.

---

## Pattern 9: Code Review Prompt

### Pattern Name
**Code Review Prompt** (Check Bugs, Edge Cases, Security, and Performance)

### Purpose
Ask the AI to act as a senior reviewer and inspect your code for hidden bugs, edge cases, unsafe patterns, and performance issues before you submit it.

### Why It Is Useful
When you write code yourself, it is easy to miss subtle Python traps (like `bool` being a subclass of `int`, `eval()` risks, or mutable default arguments). A structured review prompt catches issues early.

### Weak BEFORE Prompt
```text
Review my code.
```

### Improved AFTER Prompt
```text
Act as a Senior Python Developer reviewing `demo.py` before my internship submission.

Check specifically for:
1. Bugs & Edge Cases: empty inputs, `True`/`False` passed as numbers, negative values, floating-point rounding, blank strings.
2. Security Issues: unsafe use of `eval()`, `exec()`, or unvalidated user input.
3. Performance & Maintainability: unnecessary loops, duplicated validation logic, or missing docstrings.

Output format:
- List findings grouped by severity (High / Medium / Low).
- For each finding, cite the exact function name, explain the risk in simple words, and show a short fix.
- If no security issues exist, state that explicitly.
```

### Explanation of the Improvement
- **Specific review checklist:** Bugs, edge cases, security, and performance—not a vague "thoughts?".
- **Actionable output format:** Requests severity levels, exact function names, simple explanations, and short fixes.
- **No false alarms:** Tells the AI to explicitly state when a category has no issues.

### Practical Python Example
During a review of an early draft of `demo.py`, a review check catches:
```python
# Potential bug if bool check is missing:
isinstance(True, (int, float))   # Evaluates to True in Python!
sum([True, 85]) / 2              # Silently computes (1 + 85) / 2 = 43.0!

# Fixed check in validate_marks():
if isinstance(mark, bool) or not isinstance(mark, (int, float)):
    raise TypeError(...)
```

### Expected Result
A structured review table highlighting:
- **High/Medium Bug Caught:** `bool` passes `isinstance(mark, (int, float))` unless explicitly excluded.
- **Security:** No `eval()`, file writes, or shell calls—safe pure functions.
- **Maintainability:** Validation logic is centralized in `validate_marks()` instead of duplicated across `calculate_average()` and `evaluate_student()`.

---

## Pattern 10: Step-by-Step Implementation Prompt

### Pattern Name
**Step-by-Step Implementation Prompt** (Break a Complex Task into Small Milestones)

### Purpose
Break a larger coding task into small, sequential steps so each step can be written, understood, and tested before moving to the next.

### Why It Is Useful
Asking AI to build an entire application in one giant prompt often creates tangled, buggy code that is hard for a beginner to read. Building step by step keeps each function small, clean, and verified.

### Weak BEFORE Prompt
```text
Build a complete Student Marks Calculator app with validation, grades, class summary, demo output, and unit tests.
```

### Improved AFTER Prompt
```text
Let's build a Student Marks Calculator in Python (`demo.py` + `test_demo.py`) in 4 small steps. Follow ONLY Step 1 right now and wait for my confirmation before moving to Step 2.

Plan:
- Step 1: Implement `validate_marks(marks)` and `calculate_average(marks)` with full input validation.
- Step 2: Implement `assign_grade(average)` and `evaluate_student(name, marks)`.
- Step 3: Implement `summarize_class(students)`, `format_student_report(report)`, and `run_demo()`.
- Step 4: Write `test_demo.py` using `unittest` covering normal, boundary, and invalid cases.

For Step 1:
- Keep functions short and beginner-friendly.
- Show 3 quick manual check calls to verify Step 1 works before we move to Step 2.
```

### Explanation of the Improvement
- **Clear milestone breakdown:** Divides the app into 4 logical layers (validation -> evaluation -> reporting -> tests).
- **Controlled pacing:** Stops after Step 1 so the beginner can test and understand each layer before adding more code.
- **Verification built in:** Requires quick verification checks at the end of the step.

### Practical Python Example
```python
# Step 1 complete & verified before building Steps 2-4:
print(calculate_average([80, 90, 100]))  # 90.0
print(calculate_average([80, 81, 80]))   # 80.33
# validate_marks([]) -> raises ValueError
```

### Expected Result
Each layer is tested and solid before the next layer depends on it, resulting in modular code (`demo.py`) where `evaluate_student` cleanly reuses `validate_marks` and `assign_grade`, and `test_demo.py` verifies every layer.
