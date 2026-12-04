import unittest

from grade_model import calculate_gpa, percentage_to_grade_points
from streamlit.testing.v1 import AppTest


class GpaModelTests(unittest.TestCase):
    def test_credit_weighted_average(self):
        credits, gpa = calculate_gpa([
            {"credits": 3, "percentage": 95}, {"credits": 4, "percentage": 85}
        ])
        self.assertEqual(credits, 7)
        self.assertAlmostEqual(gpa, 24 / 7)

    def test_no_courses(self):
        self.assertEqual(calculate_gpa([]), (0, None))

    def test_fractional_credits(self):
        self.assertEqual(calculate_gpa([
            {"credits": 1.5, "percentage": 100}, {"credits": 0.5, "percentage": 75}
        ]), (2, 3.5))

    def test_percentage_boundaries(self):
        for percentage, expected in [(0, 0), (59.99, 0), (60, 1), (89.99, 3),
                                     (90, 4), (92.99, 4), (93, 4), (100, 4)]:
            with self.subTest(percentage=percentage):
                self.assertEqual(percentage_to_grade_points(percentage), expected)

    def test_invalid_percentages(self):
        for percentage in (-0.01, 100.01, float("nan")):
            with self.subTest(percentage=percentage), self.assertRaises(ValueError):
                percentage_to_grade_points(percentage)


class GpaAppTests(unittest.TestCase):
    def setUp(self):
        self.app = AppTest.from_file("project.py").run()
        self.assertFalse(self.app.exception)

    def click_add(self):
        next(button for button in self.app.button if button.label == "Add class").click().run()
        self.assertFalse(self.app.exception)

    def add(self, name, credits, percentage):
        self.app.text_input(key="new_name").set_value(name)
        self.app.number_input(key="new_credits").set_value(credits)
        self.app.number_input(key="new_percentage").set_value(percentage)
        self.click_add()

    def assert_gpa(self, expected):
        self.assertFalse(self.app.exception)
        metric = next(metric for metric in self.app.metric if metric.label == "Projected GPA")
        self.assertEqual(metric.value, expected)

    def test_empty_setup(self):
        self.assert_gpa("—")
        self.assertIn("Add your first class", self.app.info[0].value)

    def test_sidebar_preview_before_adding(self):
        self.app.number_input(key="new_percentage").set_value(89).run()
        self.assertEqual(self.app.sidebar.metric[0].value, "3.00")
        self.assert_gpa("—")
        self.assertEqual(len(self.app.slider), 0)

    def test_custom_syllabus_cutoff_applies_to_one_class(self):
        self.app.number_input(key="cutoff_A").set_value(93).run()
        self.app.number_input(key="new_percentage").set_value(91).run()
        self.assertEqual(self.app.sidebar.metric[0].value, "3.00")
        self.add("Calculus", 3, 91)
        self.assert_gpa("3.00 / 4.00")
        self.add("Chemistry", 3, 91)
        self.assert_gpa("3.50 / 4.00")

    def test_invalid_cutoffs_do_not_add_course(self):
        self.app.number_input(key="cutoff_A").set_value(79).run()
        self.assertEqual(self.app.sidebar.metric[0].value, "—")
        self.add("Calculus", 3, 91)
        self.assertEqual(len(self.app.slider), 0)
        self.assertIn("strictly decreasing", self.app.error[0].value)

    def test_two_classes(self):
        self.add("Calculus", 3, 95)
        self.add("Chemistry", 4, 85)
        self.assert_gpa("3.43 / 4.00")

    def test_decimal_entry_and_reverse_sync(self):
        self.add("Calculus", 3, 95)
        self.add("Chemistry", 4, 85)
        self.app.number_input(key="percentage_1").set_value(89.99).run()
        self.assertEqual(self.app.slider(key="slider_1").value, 89.99)
        self.assert_gpa("3.43 / 4.00")
        self.app.slider(key="slider_1").set_value(90).run()
        self.assertEqual(self.app.number_input(key="percentage_1").value, 90)
        self.assert_gpa("4.00 / 4.00")

    def test_percentage_ticks(self):
        self.add("Calculus", 3, 95)
        self.assertEqual(self.app.slider(key="slider_0").max, 100)
        ruler = next(element.proto.body for element in self.app.get("html")
                     if 'class="gpa-ticks"' in element.proto.body)
        self.assertEqual(ruler.count('class="gpa-tick"'), 101)
        self.assertIn('left:100%">100</span>', ruler)

    def test_zero_credit_rejected_then_corrected(self):
        self.add("Calculus", 0, 95)
        self.assertIn("greater than zero", self.app.error[0].value)
        self.assert_gpa("—")
        self.add("Calculus", 3, 95)
        self.app.number_input(key="credits_0").set_value(0).run()
        self.assert_gpa("—")
        self.app.number_input(key="credits_0").set_value(3).run()
        self.assert_gpa("4.00 / 4.00")

    def test_duplicate_rejected(self):
        self.add("Calculus", 3, 95)
        self.add("calculus", 4, 75)
        self.assertIn("distinct name", self.app.error[0].value)
        self.assertEqual(len(self.app.slider), 1)

    def test_remove_and_reset(self):
        self.add("Calculus", 3, 95)
        self.add("Chemistry", 4, 85)
        self.app.button(key="remove_0").click().run()
        self.assert_gpa("3.00 / 4.00")
        self.app.button(key="reset").click().run()
        self.assertEqual(self.app.sidebar.metric[0].value, "0.00")
        self.assert_gpa("—")


if __name__ == "__main__":
    unittest.main()
