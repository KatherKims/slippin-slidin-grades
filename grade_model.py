"""Convert percentage grades and calculate a credit-weighted GPA."""
from math import fsum


GRADE_SCALE = (
    (93, 4.0), (90, 3.7), (87, 3.3), (83, 3.0),
    (80, 2.7), (77, 2.3), (73, 2.0), (70, 1.7),
    (67, 1.3), (63, 1.0), (60, 0.7), (0, 0.0),
)


def percentage_to_grade_points(percentage):
    """Use the example plus/minus cutoffs shown in the calculator."""
    if not 0 <= percentage <= 100:
        raise ValueError("Percentage must be between 0 and 100.")
    return next(points for cutoff, points in GRADE_SCALE if percentage >= cutoff)


def calculate_gpa(courses):
    """Return total GPA-bearing credits and the weighted GPA, if defined."""
    total_credits = fsum(course["credits"] for course in courses)
    if total_credits == 0:
        return total_credits, None
    weighted_points = fsum(
        course["credits"] * percentage_to_grade_points(course["percentage"])
        for course in courses
    )
    return total_credits, weighted_points / total_credits
