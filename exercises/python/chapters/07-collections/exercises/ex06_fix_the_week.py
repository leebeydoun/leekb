"""Exercise 6: Fix the week (debugging exercise)

This program should print:

    First day: Mon
    Last day: Sun
    Weekend: ['Sat', 'Sun']

It has three mistakes, one in each print line. Two of them make it print the wrong day, and one stops
it with an error. Run it, read what it prints, and fix each index or slice.
"""

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
print(f"First day: {days[1]}")
print(f"Last day: {days[7]}")
print(f"Weekend: {days[5:6]}")
