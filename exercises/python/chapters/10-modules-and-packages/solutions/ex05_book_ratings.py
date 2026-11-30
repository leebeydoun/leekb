"""Exercise 5: Book ratings (solution)"""

import statistics
from collections import Counter

ratings = [4, 5, 3, 4, 4, 2, 5, 4, 3, 5]

print(f"Ratings: {len(ratings)}")
print(f"Mean: {statistics.mean(ratings)}")
print(f"Median: {statistics.median(ratings)}")

counts = Counter(ratings)
# range counts down from 5 to 1; a rating nobody gave has a count of 0
for stars in range(5, 0, -1):
    print(f"Rated {stars}: {counts[stars]}")
