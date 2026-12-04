"""Юніт-тести для модуля src.gradebook."""

import unittest
from src.gradebook import (
    add_grade,
    calculate_average,
    calculate_median,
    generate_summary,
    get_letter_grade,
    get_top_students,
)


class TestGradebook(unittest.TestCase):
    """Набір модульних тестів для перевірки функцій журналу оцінок."""

    def setUp(self) -> None:
        self.book = {
            "Олена Коваль": [95.0, 91.0, 94.0],
            "Іван Мельник": [78.0, 82.0, 80.0],
            "Марія Ткаченко": [60.0, 58.0, 62.0],
        }

    def test_add_grade_valid(self) -> None:
        book = {}
        add_grade(book, "  Андрій Бондар  ", 88)
        add_grade(book, "Андрій Бондар", 92.5)
        self.assertEqual(book["Андрій Бондар"], [88.0, 92.5])

    def test_add_grade_invalid_inputs(self) -> None:
        book = {}
        with self.assertRaises(ValueError):
            add_grade(book, "   ", 85)
        with self.assertRaises(ValueError):
            add_grade(book, "Тарас", 105)
        with self.assertRaises(ValueError):
            add_grade(book, "Тарас", -5)

    def test_calculate_average(self) -> None:
        self.assertEqual(calculate_average([90, 95, 100]), 95.0)
        self.assertEqual(calculate_average([81, 82]), 81.5)
        with self.assertRaises(ValueError):
            calculate_average([])

    def test_calculate_median_odd_and_even(self) -> None:
        self.assertEqual(calculate_median([70, 95, 80]), 80.0)
        self.assertEqual(calculate_median([70, 80, 90, 100]), 85.0)
        with self.assertRaises(ValueError):
            calculate_median([])

    def test_get_letter_grade_ects(self) -> None:
        self.assertEqual(get_letter_grade(95), "A")
        self.assertEqual(get_letter_grade(85), "B")
        self.assertEqual(get_letter_grade(75), "C")
        self.assertEqual(get_letter_grade(65), "D")
        self.assertEqual(get_letter_grade(60), "E")
        self.assertEqual(get_letter_grade(50), "F")
        with self.assertRaises(ValueError):
            get_letter_grade(101)

    def test_get_top_students(self) -> None:
        self.assertEqual(get_top_students(self.book, threshold=90.0), ["Олена Коваль"])
        self.assertEqual(
            get_top_students(self.book, threshold=80.0),
            ["Іван Мельник", "Олена Коваль"],
        )

    def test_generate_summary(self) -> None:
        summary = generate_summary(self.book)
        self.assertEqual(summary["Олена Коваль"]["count"], 3)
        self.assertEqual(summary["Олена Коваль"]["average"], 93.33)
        self.assertEqual(summary["Олена Коваль"]["median"], 94.0)
        self.assertEqual(summary["Олена Коваль"]["ects"], "A")
        self.assertEqual(summary["Марія Ткаченко"]["ects"], "E")


if __name__ == "__main__":
    unittest.main()
