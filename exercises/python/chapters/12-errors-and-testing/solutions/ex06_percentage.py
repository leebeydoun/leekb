"""Exercise 6: Percentage (solution)"""


def percentage(marks, out_of):
    if out_of <= 0:
        raise ValueError(f"out_of must be more than 0, not {out_of}")
    if marks < 0:
        raise ValueError(f"marks can't be negative, but it was {marks}")
    if marks > out_of:
        raise ValueError(f"marks can't be more than {out_of}, but it was {marks}")
    return marks / out_of * 100


print(percentage(18, 20))
