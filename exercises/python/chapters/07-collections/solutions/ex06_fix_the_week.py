"""Exercise 6: Fix the week (solution)

1. Indexes start at 0, so the first day is days[0], not days[1].
2. The list has 7 items, so the last index is 6. days[7] stopped the program with an IndexError.
   days[-1] works too, and keeps working if the list changes length.
3. A slice stops before its second number, so days[5:6] held only "Sat". days[5:7], or days[5:],
   takes both weekend days.
"""

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
print(f"First day: {days[0]}")
print(f"Last day: {days[-1]}")
print(f"Weekend: {days[5:]}")
