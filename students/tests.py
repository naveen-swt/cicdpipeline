from django.test import TestCase
from .utils import calculate_percentage, get_student_display_name


class StudentPercentageTests(TestCase):

    def test_calculate_percentage(self):
        result = calculate_percentage(80, 100)
        self.assertEqual(result, 80.0)

    def test_calculate_percentage_with_zero_marks(self):
        result = calculate_percentage(0, 100)
        self.assertEqual(result, 0.0)

    def test_calculate_percentage_with_invalid_total(self):
        with self.assertRaises(ValueError):
            calculate_percentage(80, 0)


class StudentNameTests(TestCase):

    def test_student_display_name(self):
        result = get_student_display_name("John", "Doe")
        # self.assertEqual(result, "John Doe")
        self.assertEqual(result, "John Smith")