"""Exercise 8: Fix the imports (debugging exercise)

This program should print:

    Longest side: 5.0
    Middle value: 4
    Most common letter: s

It has three mistakes, each to do with importing. Run it, read the last line of the error message,
fix that mistake, and repeat until the program prints all three lines. Keep the three import lines,
but correct them.
"""

import maths
from statistics import middle
import collections

print("Longest side:", math.hypot(3, 4))
print("Middle value:", middle([9, 3, 4]))
print("Most common letter:", Counter("possesses").most_common(1)[0][0])
