"""Exercise 9: Fix the score (solution)"""

score = 0


def add_points(score, points):
    """Return the score after adding points to it."""
    return score + points


score = add_points(score, 5)
score = add_points(score, 3)
print(f"Score: {score}")
