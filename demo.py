"""Student Marks Calculator - Practical Demonstration for Task 7.

This beginner-friendly Python application calculates student totals, averages,
letter grades, pass/fail status, and class summaries while validating inputs.
It serves as the working reference project for the 10 coding prompt patterns.
"""

from typing import Dict, List, Union

Number = Union[int, float]

PASS_THRESHOLD = 40.0
MIN_MARK = 0.0
MAX_MARK = 100.0


def validate_marks(marks: List[Number]) -> List[float]:
    """Validate a list of subject marks and return them as floats.

    Raises:
        TypeError: If marks is not a list/tuple or contains non-numeric values.
        ValueError: If marks is empty or any mark is outside [0, 100].
    """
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


def assign_grade(average: Number) -> str:
    """Assign a letter grade based on a validated average score (0-100)."""
    if isinstance(average, bool) or not isinstance(average, (int, float)):
        raise TypeError("average must be a number.")
    if average < MIN_MARK or average > MAX_MARK:
        raise ValueError(f"average must be between {MIN_MARK} and {MAX_MARK}.")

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


def evaluate_student(name: str, marks: List[Number]) -> Dict[str, Union[str, float, bool, int]]:
    """Evaluate a single student's marks and return a structured report."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Student name must be a non-empty string.")

    valid_marks = validate_marks(marks)
    total = round(sum(valid_marks), 2)
    average = round(total / len(valid_marks), 2)
    grade = assign_grade(average)
    passed = all(mark >= PASS_THRESHOLD for mark in valid_marks)

    return {
        "name": name.strip(),
        "subjects": len(valid_marks),
        "total": total,
        "average": average,
        "grade": grade,
        "passed": passed,
    }


def summarize_class(
    students: List[Dict[str, Union[str, List[Number]]]]
) -> Dict[str, Union[int, float, str, List[Dict[str, Union[str, float, bool, int]]]]]:
    """Evaluate a list of student records and compute class-level statistics."""
    if not isinstance(students, list) or len(students) == 0:
        raise ValueError("students must be a non-empty list.")

    reports = [evaluate_student(student["name"], student["marks"]) for student in students]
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


def format_student_report(report: Dict[str, Union[str, float, bool, int]]) -> str:
    """Format a student evaluation dictionary into a readable single-line summary."""
    status = "PASS" if report["passed"] else "FAIL"
    return (
        f"{report['name']:<12} | Subjects: {report['subjects']} | "
        f"Total: {report['total']:>6.2f} | Avg: {report['average']:>6.2f}% | "
        f"Grade: {report['grade']:<2} | Status: {status}"
    )


def run_demo() -> None:
    """Run a complete beginner-friendly demonstration of the calculator."""
    print("=" * 72)
    print("TASK 7 DEMO: STUDENT MARKS CALCULATOR")
    print("=" * 72)

    sample_students = [
        {"name": "Aarav", "marks": [92, 88, 95, 91]},
        {"name": "Priya", "marks": [78, 84, 80, 76]},
        {"name": "Rohan", "marks": [65, 35, 72, 60]},  # Fails one subject (< 40)
        {"name": "Meera", "marks": [40, 40, 40, 40]},  # Boundary pass case
    ]

    summary = summarize_class(sample_students)
    print("\n1. Student Reports:")
    print("-" * 72)
    for report in summary["reports"]:
        print(format_student_report(report))

    print("\n2. Class Summary:")
    print("-" * 72)
    print(f"Total Students : {summary['total_students']}")
    print(f"Passed         : {summary['passed_count']}")
    print(f"Failed         : {summary['failed_count']}")
    print(f"Class Average  : {summary['class_average']:.2f}%")
    print(f"Top Performer  : {summary['top_student']} ({summary['top_average']:.2f}%)")

    print("\n3. Invalid Input Handling Examples:")
    print("-" * 72)
    invalid_cases = [
        ("Empty marks list", "Kiran", []),
        ("Out-of-range mark (>100)", "Kiran", [85, 105, 90]),
        ("Negative mark (<0)", "Kiran", [-5, 70, 80]),
        ("Non-numeric mark", "Kiran", [80, "ninety", 75]),
        ("Blank student name", "   ", [70, 80]),
    ]

    for label, name, marks in invalid_cases:
        try:
            evaluate_student(name, marks)
        except (TypeError, ValueError) as exc:
            print(f"[Handled] {label:<26} -> {type(exc).__name__}: {exc}")

    print("=" * 72)


if __name__ == "__main__":
    run_demo()
