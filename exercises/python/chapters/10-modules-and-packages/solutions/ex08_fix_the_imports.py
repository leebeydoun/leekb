"""Exercise 8: Fix the imports (solution)"""

import math
from statistics import median
from collections import Counter

print("Longest side:", math.hypot(3, 4))
print("Middle value:", median([9, 3, 4]))
print("Most common letter:", Counter("possesses").most_common(1)[0][0])
