"""Exercise 9: Fix the score (debugging exercise)

This program should add 5 points and then 3 points to a score that starts at 0, and print:

    Score: 8

Run it and read the error. Then change add_points so it takes two parameters, score and points,
and returns the new score. Change the two calls so they store what add_points returns back in
score. Don't use the global statement.
"""

score = 0


def add_points(points):
    score = score + points


add_points(5)
add_points(3)
print(f"Score: {score}")
