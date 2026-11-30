"""Exercise 7: Birthday weekdays (solution)"""

from collections import Counter
from datetime import date

birthdays = {
    "Ada": "2027-12-10",
    "Alan": "2027-06-23",
    "Grace": "2027-12-09",
    "Tim": "2027-06-08",
    "Linus": "2027-03-04",
    "Margaret": "2027-09-30",
}

weekdays = Counter()
for name, text in birthdays.items():
    weekday = date.fromisoformat(text).strftime("%A")
    print(f"{name}: {weekday}")
    # a Counter starts every count at 0, so += 1 works the first time too
    weekdays[weekday] += 1

# most_common(1) gives a list holding one (day, count) tuple
day, count = weekdays.most_common(1)[0]
print(f"Most common: {day} ({count})")
