"""Convert percentage grades and calculate a credit-weighted GPA."""
from math import fsum


# The letter-to-point scale is from Texas A&M Student Rule 10.3.
# Percentage cutoffs are editable syllabus assumptions, not university policy.
GRADE_POINTS = {"A": 4.0, "B": 3.0, "C": 2.0, "D": 1.0, "F": 0.0}
DEFAULT_CUTOFFS = (90, 80, 70, 60)


def valid_cutoffs(cutoffs):
    return len(cutoffs) == 4 and 100 >= cutoffs[0] > cutoffs[1] > cutoffs[2] > cutoffs[3] > 0


def percentage_to_grade_points(percentage, cutoffs=DEFAULT_CUTOFFS):
    """Apply the course cutoffs, then map the letter to Texas A&M points."""
    if not 0 <= percentage <= 100:
        raise ValueError("Percentage must be between 0 and 100.")
    if not valid_cutoffs(cutoffs):
        raise ValueError("Cutoffs must decrease from A through D and be above zero.")
    for letter, cutoff in zip(GRADE_POINTS, (*cutoffs, 0)):
        if percentage >= cutoff:
            return GRADE_POINTS[letter]


def calculate_gpa(courses):
    """Return total GPA-bearing credits and the weighted GPA, if defined."""
    total_credits = fsum(course["credits"] for course in courses)
    if total_credits == 0:
        return total_credits, None
    weighted_points = fsum(
        course["credits"] * percentage_to_grade_points(
            course["percentage"], course.get("cutoffs", DEFAULT_CUTOFFS)
        )
        for course in courses
    )
    return total_credits, weighted_points / total_credits
