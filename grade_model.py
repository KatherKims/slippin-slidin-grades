from math import fsum, isfinite


def validate_weight(weight):
    if not isfinite(weight) or not 0 < weight <= 100:
        raise ValueError("Weight must be greater than 0% and at most 100%.")


def calculate_weighted_grade(categories):
    """Return the total weight and earned percentage points without rescaling."""
    total_weight = fsum(category["weight"] for category in categories)
    weighted_score = fsum(
        category["weight"] * category["score"] / 100 for category in categories
    )
    return total_weight, weighted_score


def get_letter_grade(score):
    """Return the letter and its display color on the project's example scale."""
    scale = (
        (97, "A+", "#075635"), (93, "A", "#126342"), (90, "A-", "#216b47"),
        (87, "B+", "#38642a"), (83, "B", "#526522"), (80, "B-", "#62651b"),
        (77, "C+", "#6f6010"), (73, "C", "#76550c"), (70, "C-", "#804b11"),
        (67, "D+", "#94420d"), (63, "D", "#a23816"), (60, "D-", "#a1271f"),
        (0, "F", "#861f2b"),
    )
    for cutoff, letter, color in scale:
        if score >= cutoff:
            return letter, color
    return "F", "#861f2b"
