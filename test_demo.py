"""Unit tests for the Student Marks Calculator (demo.py).

Covers:
1. Normal cases (valid marks, grading, class summary, formatting)
2. Edge cases (boundary marks 0, 40, 100; single subject; floats; single failed subject)
3. Invalid inputs (empty lists, out-of-range marks, booleans, strings, blank names)
"""

import unittest

from demo import (
    assign_grade,
    calculate_average,
    evaluate_student,
    format_student_report,
    summarize_class,
    validate_marks,
)


class TestValidateMarks(unittest.TestCase):
    """Tests for validate_marks()."""

    def test_valid_integer_and_float_marks(self):
        self.assertEqual(validate_marks([80, 90.5, 100, 0]), [80.0, 90.5, 100.0, 0.0])

    def test_valid_tuple_marks(self):
        self.assertEqual(validate_marks((50, 60)), [50.0, 60.0])

    def test_empty_marks_raises_value_error(self):
        with self.assertRaises(ValueError):
            validate_marks([])

    def test_non_list_input_raises_type_error(self):
        with self.assertRaises(TypeError):
            validate_marks("80, 90")

    def test_negative_mark_raises_value_error(self):
        with self.assertRaises(ValueError):
            validate_marks([80, -1, 90])

    def test_mark_above_100_raises_value_error(self):
        with self.assertRaises(ValueError):
            validate_marks([80, 100.1])

    def test_non_numeric_mark_raises_type_error(self):
        with self.assertRaises(TypeError):
            validate_marks([80, "90"])

    def test_boolean_mark_raises_type_error(self):
        with self.assertRaises(TypeError):
            validate_marks([True, 85])


class TestCalculationsAndGrades(unittest.TestCase):
    """Tests for calculate_average() and assign_grade()."""

    def test_calculate_average_normal(self):
        self.assertEqual(calculate_average([80, 90, 100]), 90.0)

    def test_calculate_average_rounding(self):
        self.assertEqual(calculate_average([80, 81, 82]), 81.0)
        self.assertEqual(calculate_average([80, 81, 80]), 80.33)

    def test_calculate_average_single_subject(self):
        self.assertEqual(calculate_average([40]), 40.0)

    def test_grade_boundaries(self):
        self.assertEqual(assign_grade(100), "A+")
        self.assertEqual(assign_grade(90), "A+")
        self.assertEqual(assign_grade(89.99), "A")
        self.assertEqual(assign_grade(80), "A")
        self.assertEqual(assign_grade(70), "B")
        self.assertEqual(assign_grade(60), "C")
        self.assertEqual(assign_grade(50), "D")
        self.assertEqual(assign_grade(40), "E")
        self.assertEqual(assign_grade(39.99), "F")
        self.assertEqual(assign_grade(0), "F")

    def test_assign_grade_invalid_inputs(self):
        with self.assertRaises(ValueError):
            assign_grade(-5)
        with self.assertRaises(ValueError):
            assign_grade(105)
        with self.assertRaises(TypeError):
            assign_grade(True)
        with self.assertRaises(TypeError):
            assign_grade("A")


class TestStudentAndClassEvaluation(unittest.TestCase):
    """Tests for evaluate_student(), summarize_class(), and format_student_report()."""

    def test_evaluate_passing_student(self):
        report = evaluate_student("  Aarav  ", [92, 88, 95, 91])
        self.assertEqual(report["name"], "Aarav")
        self.assertEqual(report["subjects"], 4)
        self.assertEqual(report["total"], 366.0)
        self.assertEqual(report["average"], 91.5)
        self.assertEqual(report["grade"], "A+")
        self.assertTrue(report["passed"])

    def test_evaluate_student_fails_if_one_subject_below_threshold(self):
        # Average is 58.0 (>= 40), but second mark is 35 (< 40) -> FAIL
        report = evaluate_student("Rohan", [65, 35, 72, 60])
        self.assertEqual(report["average"], 58.0)
        self.assertEqual(report["grade"], "D")
        self.assertFalse(report["passed"])

    def test_evaluate_student_boundary_pass(self):
        report = evaluate_student("Meera", [40, 40, 40])
        self.assertEqual(report["average"], 40.0)
        self.assertEqual(report["grade"], "E")
        self.assertTrue(report["passed"])

    def test_evaluate_student_invalid_name(self):
        with self.assertRaises(ValueError):
            evaluate_student("", [80, 90])
        with self.assertRaises(ValueError):
            evaluate_student("   ", [80, 90])
        with self.assertRaises(ValueError):
            evaluate_student(123, [80, 90])

    def test_summarize_class(self):
        students = [
            {"name": "Aarav", "marks": [90, 90]},
            {"name": "Rohan", "marks": [30, 50]},
        ]
        summary = summarize_class(students)
        self.assertEqual(summary["total_students"], 2)
        self.assertEqual(summary["passed_count"], 1)
        self.assertEqual(summary["failed_count"], 1)
        self.assertEqual(summary["class_average"], 65.0)
        self.assertEqual(summary["top_student"], "Aarav")
        self.assertEqual(summary["top_average"], 90.0)
        self.assertEqual(len(summary["reports"]), 2)

    def test_summarize_class_empty_raises_value_error(self):
        with self.assertRaises(ValueError):
            summarize_class([])

    def test_format_student_report(self):
        report = evaluate_student("Priya", [80, 80])
        formatted = format_student_report(report)
        self.assertIn("Priya", formatted)
        self.assertIn("80.00%", formatted)
        self.assertIn("PASS", formatted)


if __name__ == "__main__":
    unittest.main(verbosity=2)
