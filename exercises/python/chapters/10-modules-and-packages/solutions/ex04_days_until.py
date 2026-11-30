"""Exercise 4: Days until (solution)"""

from datetime import date

today = date.fromisoformat(input("Today's date (YYYY-MM-DD): "))
event = date.fromisoformat(input("Event date (YYYY-MM-DD): "))
# subtracting two dates gives a timedelta, which counts the days between them
days = (event - today).days

# %A stands for the full name of the day of the week
weekday = event.strftime("%A")

print(f"It falls on a {weekday}.")
if days > 0:
    print(f"Days to go: {days}")
elif days == 0:
    print("That's today!")
else:
    print(f"That was {-days} days ago.")
