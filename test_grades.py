import unittest

from grade_model import calculate_gpa
from streamlit.testing.v1 import AppTest


class GpaModelTests(unittest.TestCase):
    def test_credit_weighted_average(self):
        credits, gpa = calculate_gpa([{"credits": 3, "points": 4}, {"credits": 4, "points": 3}])
        self.assertEqual(credits, 7)
        self.assertAlmostEqual(gpa, 24 / 7)

    def test_no_courses(self):
        self.assertEqual(calculate_gpa([]), (0, None))

    def test_fractional_credits(self):
        credits, gpa = calculate_gpa([{"credits": 1.5, "points": 4}, {"credits": 0.5, "points": 2}])
        self.assertEqual((credits, gpa), (2, 3.5))


class GpaAppTests(unittest.TestCase):
    def setUp(self):
        self.app = AppTest.from_file("app.py").run()
        self.assertFalse(self.app.exception)

    def add(self, name, credits, points):
        self.app.text_input(key="new_name").set_value(name)
        self.app.number_input(key="new_credits").set_value(credits)
        self.app.number_input(key="new_points").set_value(points)
        next(button for button in self.app.button if button.label == "Add class").click().run()
        self.assertFalse(self.app.exception)

    def assert_gpa(self, expected):
        self.assertFalse(self.app.exception)
        self.assertEqual(self.app.metric[0].value, expected)

    def test_empty_setup(self):
        self.assert_gpa("—")
        self.assertIn("add your first class", self.app.info[0].value)

    def test_two_classes(self):
        self.add("Calculus", 3, 4)
        self.add("Chemistry", 4, 3)
        self.assert_gpa("3.43 / 4.00")

    def test_decimal_entry_and_reverse_sync(self):
        self.add("Calculus", 3, 4)
        self.add("Chemistry", 4, 3)
        self.app.number_input(key="points_1").set_value(3.50).run()
        self.assertEqual(self.app.slider(key="slider_1").value, 3.50)
        self.assert_gpa("3.71 / 4.00")
        self.app.slider(key="slider_1").set_value(3.75).run()
        self.assertEqual(self.app.number_input(key="points_1").value, 3.75)
        self.assert_gpa("3.86 / 4.00")

    def test_five_point_scale(self):
        self.app.number_input(key="scale").set_value(5).run()
        self.add("Calculus", 3, 5)
        self.assertEqual(self.app.slider(key="slider_0").max, 5)
        ruler = next(element.proto.body for element in self.app.get("html")
                     if 'class="gpa-ticks"' in element.proto.body)
        self.assertEqual(ruler.count('class="gpa-tick"'), 6)
        self.assertIn('left:20%">1</span>', ruler)
        self.assertIn('left:100%">5</span>', ruler)
        self.assert_gpa("5.00 / 5.00")

    def test_lowering_scale_caps_points(self):
        self.add("Calculus", 3, 4)
        self.app.number_input(key="scale").set_value(3).run()
        self.assertEqual(self.app.slider(key="slider_0").value, 3)
        self.assertEqual(self.app.number_input(key="points_0").value, 3)
        self.assert_gpa("3.00 / 3.00")

    def test_zero_grade_points(self):
        self.add("Calculus", 3, 0)
        self.assert_gpa("0.00 / 4.00")

    def test_zero_credit_rejected_then_corrected(self):
        self.add("Calculus", 0, 4)
        self.assertIn("greater than zero", self.app.error[0].value)
        self.assert_gpa("—")
        self.add("Calculus", 3, 4)
        self.app.number_input(key="credits_0").set_value(0).run()
        self.assert_gpa("—")
        self.app.number_input(key="credits_0").set_value(3).run()
        self.assert_gpa("4.00 / 4.00")

    def test_duplicate_rejected(self):
        self.add("Calculus", 3, 4)
        self.add("calculus", 4, 2)
        self.assertIn("distinct name", self.app.error[0].value)
        self.assertEqual(len(self.app.slider), 1)
        self.assert_gpa("4.00 / 4.00")

    def test_remove_and_reset(self):
        self.app.number_input(key="scale").set_value(5).run()
        self.add("Calculus", 3, 5)
        self.add("Chemistry", 4, 3)
        self.app.button(key="remove_0").click().run()
        self.assert_gpa("3.00 / 5.00")
        self.app.button(key="reset").click().run()
        self.assertEqual(self.app.number_input(key="scale").value, 4)
        self.assert_gpa("—")


if __name__ == "__main__":
    unittest.main()
