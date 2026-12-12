# Ready-to-Use Coding Prompt Examples (Templates & Practical Prompts)

This file contains copy-and-paste prompts for all **10 coding prompt patterns**. Replace the text inside `[square brackets]` with your own project details.

---

## 1. Give Context

```text
I am building [project name / short description] in [programming language & version, e.g., Python 3.14] using [allowed libraries, e.g., only the Python standard library].

Write a function `[function_name(params)]` that:
- Accepts [input types and constraints].
- Handles invalid inputs by raising [specific exceptions].
- Returns [exact return type and format].
- Includes type hints and a concise docstring suitable for a beginner.
```

**Filled Example (Student Marks Calculator):**
```text
I am building a beginner-friendly Student Marks Calculator in Python 3.14 using only the Python standard library.

Write a function `calculate_average(marks)` that:
- Accepts a list or tuple of numbers between 0 and 100.
- Raises `ValueError` for empty lists or out-of-range marks, and `TypeError` for non-numeric values (including booleans).
- Returns the average as a float rounded to 2 decimal places.
- Includes type hints and a concise docstring.
```

---

## 2. Show Examples

```text
Write a [language] function `[function_name(params)]` that follows these exact rules and input/output examples.

Rules:
- [Rule 1]
- [Rule 2]

Examples:
1. Input: [sample input 1]
   Output: [expected output 1]

2. Input: [edge/tricky input 2]
   Output: [expected output 2]

3. Invalid Input: [bad input 3]
   Expected Behavior: Raises [ExceptionType] with a clear message.
```

**Filled Example:**
```text
Write a Python function `evaluate_student(name, marks)` for our Student Marks Calculator.

Rules:
- A student passes ONLY if every mark is >= 40.0.
- Strip leading/trailing whitespace from `name`.

Examples:
1. Input: evaluate_student("  Aarav  ", [92, 88, 95, 91])
   Output: {"name": "Aarav", "subjects": 4, "total": 366.0, "average": 91.5, "grade": "A+", "passed": True}

2. Input: evaluate_student("Rohan", [65, 35, 72, 60])
   Output: {"name": "Rohan", "subjects": 4, "total": 232.0, "average": 58.0, "grade": "D", "passed": False}

3. Invalid Input: evaluate_student("   ", [80, 90])
   Expected Behavior: Raises ValueError("Student name must be a non-empty string.")
```

---

## 3. Ask for Tests

```text
Write unit tests in `[test_file.py]` using `[testing framework, e.g., Python's built-in unittest]` for `[module/functions]`.

Cover these three categories:
1. Normal cases: [list standard inputs].
2. Boundary/edge cases: [list boundary values, single items, ties, etc.].
3. Invalid inputs: [list wrong types, empty values, negative/out-of-range values].

Use clear test method names and do not use external dependencies.
```

**Filled Example:**
```text
Write unit tests in `test_demo.py` using Python's built-in `unittest` module for `validate_marks`, `calculate_average`, `assign_grade`, `evaluate_student`, and `summarize_class` in `demo.py`.

Cover these three categories:
1. Normal cases: valid integer/float marks, tuple input, passing student report, 2-student class summary.
2. Boundary/edge cases: single subject `[40]`, grade cutoffs `90`, `89.99`, `40`, `39.99`, `0`, and a student whose average is >= 40 but who failed one subject with `35`.
3. Invalid inputs: empty list `[]`, `-1`, `100.1`, `"90"`, `True`, and blank name `"   "`.
```

---

## 4. Ask for Explanations

```text
I am a [skill level, e.g., Python beginner]. Explain how `[function_name / code snippet]` works step by step.

Please cover:
1. What inputs it expects and what it returns.
2. How each loop, condition, or helper call works in plain English.
3. Why any error checks or edge-case guards are needed.
4. Walk through one small concrete example from start to finish.
```

**Filled Example:**
```text
I am a Python beginner. Explain how `summarize_class(students)` in `demo.py` works step by step.

Please cover:
1. What dictionary structure `students` expects.
2. How `reports` is built using a list comprehension.
3. How `max(reports, key=lambda r: r["average"])` finds the top performer.
4. Why we validate `not isinstance(students, list) or len(students) == 0` first.
5. Walk through a 2-student example (`Aarav` and `Rohan`).
```

---

## 5. Limit Scope

```text
In `[filename]`, update ONLY `[specific function or section]` to `[describe exact change]`.

Constraints (DO NOT change):
- Do NOT rename existing functions or change their parameters.
- Do NOT modify `[list of functions/files that must stay untouched]`.
- Keep all existing passing tests working without breaking changes.
```

**Filled Example:**
```text
In `demo.py`, update ONLY `validate_marks` and `assign_grade` so boolean values (`True` / `False`) raise a `TypeError`.

Constraints (DO NOT change):
- Do NOT rename any function or change existing parameters.
- Do NOT modify `summarize_class`, `format_student_report`, or `run_demo`.
- Keep all existing passing tests in `test_demo.py` working.
```

---

## 6. Debugging Prompt

```text
Help me debug this issue in `[filename / function_name]`:

Code:
```[language]
[paste minimal relevant code]
```

Failing Input:
`[exact call or input]`

Actual Error / Output:
`[paste full traceback or wrong output]`

Expected Behavior:
`[what should happen instead]`

Explain the root cause in simple terms and show the smallest fix.
```

**Filled Example:**
```text
Help me debug this issue in `evaluate_student`:

Code:
```python
def evaluate_student(name, marks):
    average = sum(marks) / len(marks)
    passed = average >= 40
    return {"name": name, "average": average, "passed": passed}
```

Failing Input:
`evaluate_student("Rohan", [65, 35, 72, 60])` and `evaluate_student("Kiran", [])`

Actual Error / Output:
- For Rohan: returns `passed: True` even though one mark is `35`.
- For Kiran: crashes with `ZeroDivisionError: division by zero`.

Expected Behavior:
- For Rohan: `passed: False` (all subjects must be >= 40).
- For Kiran: raises `ValueError("marks list cannot be empty.")`.
```

---

## 7. Code Improvement Prompt

```text
Refactor the following `[language]` code for readability and maintainability WITHOUT changing its external behavior, return values, or raised exceptions:

```[language]
[paste working code]
```

Improvements to apply:
- Use clear, descriptive names.
- Replace magic numbers with named constants.
- Split long functions into small single-purpose helpers.
- Add type hints and concise docstrings.
```

**Filled Example:**
```text
Refactor `check(m)` below for readability WITHOUT changing its return values or exception types:

```python
def check(m):
    if len(m) == 0:
        raise ValueError("empty")
    for x in m:
        if x < 0 or x > 100:
            raise ValueError("bad")
    a = sum(m) / len(m)
    ...
```

Improvements to apply:
- Replace `0`, `100`, and `40` with named constants (`MIN_MARK`, `MAX_MARK`, `PASS_THRESHOLD`).
- Split into `validate_marks`, `calculate_average`, and `assign_grade`.
- Add Python type hints and short docstrings.
```

---

## 8. Documentation Prompt

```text
Write `[target section: README / docstring / usage guide]` for `[file or project]` based ONLY on the actual code below.

Requirements:
- Audience: [e.g., Python beginners and code reviewers].
- Include exact commands to run the app and tests.
- Document only functions, flags, and outputs that actually exist in the code.
```

**Filled Example:**
```text
Write a beginner-friendly "How to Run" and "API Overview" section for `README.md` based ONLY on `demo.py` and `test_demo.py`.

Requirements:
- Audience: internship reviewers and Python beginners.
- Include exact commands: `python demo.py` and `python -m unittest -v test_demo.py`.
- Document only the functions implemented in `demo.py`.
```

---

## 9. Code Review Prompt

```text
Act as a Senior [Language] Developer reviewing `[filename]` before submission.

Check specifically for:
1. Bugs & Edge Cases: [empty inputs, boundary values, type traps].
2. Security Issues: [unsafe eval/exec, unvalidated input, injection risks].
3. Performance & Readability: [duplicate logic, unclear naming, missing docstrings].

Format your review by severity (High / Medium / Low) with exact function names, simple explanations, and short fixes. If a category has no issues, state that clearly.
```

**Filled Example:**
```text
Act as a Senior Python Developer reviewing `demo.py` before my internship submission.

Check specifically for:
1. Bugs & Edge Cases: empty lists, `True`/`False` passed as numbers, negative marks, blank names.
2. Security Issues: unsafe `eval()`, file operations, or unvalidated inputs.
3. Performance & Readability: duplicated validation logic or missing docstrings.

Group findings by High / Medium / Low severity and include short code fixes.
```

---

## 10. Step-by-Step Implementation Prompt

```text
Let's build `[project / feature]` in `[language]` in `[N]` small steps. Complete ONLY Step 1 right now and pause for my review before starting Step 2.

Plan:
- Step 1: [first small layer]
- Step 2: [second layer]
- Step 3: [third layer]
- Step 4: [unit tests]

For Step 1:
- Keep the code simple, well-typed, and beginner-friendly.
- Include 2-3 quick verification checks I can run immediately.
```

**Filled Example:**
```text
Let's build a Student Marks Calculator in Python (`demo.py` + `test_demo.py`) in 4 small steps. Complete ONLY Step 1 right now and wait for my review before starting Step 2.

Plan:
- Step 1: `validate_marks(marks)` and `calculate_average(marks)`.
- Step 2: `assign_grade(average)` and `evaluate_student(name, marks)`.
- Step 3: `summarize_class(students)`, `format_student_report(report)`, and `run_demo()`.
- Step 4: `test_demo.py` with normal, edge, and invalid test cases.
```
