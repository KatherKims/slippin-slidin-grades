"""Credit-weighted GPA calculation for courses graded on one common scale."""
from math import fsum


def calculate_gpa(courses):
    """Return total GPA-bearing credits and the weighted GPA, if defined."""
    total_credits = fsum(course["credits"] for course in courses)
    if total_credits == 0:
        return total_credits, None
    weighted_points = fsum(course["credits"] * course["points"] for course in courses)
    return total_credits, weighted_points / total_credits
