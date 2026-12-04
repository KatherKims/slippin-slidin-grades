import unittest

from grade_model import calculate_weighted_grade, get_letter_grade, validate_weight

try:
    from streamlit.testing.v1 import AppTest
except ModuleNotFoundError as error:
    if error.name != "streamlit":
        raise
    AppTest = None


class GradeModelTests(unittest.TestCase):
    def test_weighted_sum(self):
        self.assertEqual(calculate_weighted_grade([
            {"weight": 20, "score": 100}, {"weight": 80, "score": 80}
        ]), (100, 84))

    def test_a_minus_cutoff(self):
        self.assertEqual(get_letter_grade(90)[0], "A-")

    def test_below_passing_cutoff(self):
        self.assertEqual(get_letter_grade(59.9)[0], "F")

    def test_invalid_weights(self):
        for weight in (0, -5, 101, float("nan")):
            with self.subTest(weight=weight), self.assertRaises(ValueError):
                validate_weight(weight)


@unittest.skipIf(AppTest is None, "Streamlit is required for widget tests")
class AppTests(unittest.TestCase):
    def setUp(self):
        self.app = AppTest.from_file("app.py").run()
        self.assertFalse(self.app.exception)

    def grade(self):
        return self.app.metric[0].value

    def add_labs(self, weight=10):
        self.app.text_input(key="new_name").set_value("Labs")
        self.app.number_input(key="new_weight").set_value(weight)
        self.app.number_input(key="new_score").set_value(92)
        next(b for b in self.app.button if b.label == "Add category").click().run()
        self.assertFalse(self.app.exception)

    def test_final_exam_update(self):
        self.assertEqual(self.grade(), "85.40%")
        self.app.slider(key="score_0").set_value(90).run()
        self.assertEqual(self.grade(), "88.90%")
        self.assertEqual(self.app.number_input(key="score_input_0").value, 90)

    def test_typed_decimal_moves_slider(self):
        self.app.number_input(key="score_input_0").set_value(87.50).run()
        self.assertFalse(self.app.exception)
        self.assertEqual(self.app.slider(key="score_0").value, 87.50)
        self.assertEqual(self.grade(), "88.03%")
        self.app.slider(key="score_0").set_value(87.60).run()
        self.assertEqual(self.app.number_input(key="score_input_0").value, 87.60)
        self.assertEqual(self.grade(), "88.06%")

    def test_add_category(self):
        self.app.number_input(key="weight_1").set_value(20).run()
        self.add_labs()
        self.assertEqual(self.app.slider(key="score_4").value, 92)
        self.assertEqual(self.app.number_input(key="score_input_4").value, 92)
        self.assertEqual(self.grade(), "86.20%")

    def test_all_scores_100(self):
        for slider in self.app.slider:
            slider.set_value(100)
        self.app.run()
        self.assertEqual(self.grade(), "100.00%")
        self.assertIn("A+", self.app.metric[0].label)

    def test_all_scores_zero(self):
        for slider in self.app.slider:
            slider.set_value(0)
        self.app.run()
        self.assertEqual(self.grade(), "0.00%")
        self.assertIn("(F)", self.app.metric[0].label)

    def test_total_80(self):
        self.app.number_input(key="weight_0").set_value(15).run()
        self.assertIn("80%", self.app.warning[0].value)
        self.assertEqual(self.grade(), "69.40%")
        self.assertIn("provisional", self.app.metric[0].label.lower())

    def test_invalid_category(self):
        self.add_labs(0)
        self.assertIn("greater than 0", self.app.error[0].value)
        self.assertEqual(len(self.app.slider), 4)

    def test_complete_workflow(self):
        self.app.number_input(key="weight_1").set_value(20).run()
        self.add_labs()
        self.app.slider(key="score_4").set_value(100).run()
        self.assertEqual(self.grade(), "87.00%")
        self.app.button(key="reset").click().run()
        self.assertFalse(self.app.exception)
        self.assertEqual(len(self.app.slider), 4)
        self.assertEqual(self.app.slider(key="score_0").value, 80)
        self.assertEqual(self.app.number_input(key="score_input_0").value, 80)
        self.assertEqual(self.app.number_input(key="weight_1").value, 30)
        self.assertEqual(self.grade(), "85.40%")


if __name__ == "__main__":
    unittest.main()
