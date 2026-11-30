"""Exercise 2: Savings that never finish (debugging exercise)

Sam saves 15 pounds a week and wants to know how many weeks it takes to save at least 100 pounds.
The program should print:

    After 7 weeks Sam has 105 pounds.

Instead it never stops. Run it, press Ctrl+C to stop it, and work out why the loop's condition
never becomes False. Then change the condition so the program stops and prints the line above.
"""

savings = 0
weeks = 0
while savings != 100:
    savings = savings + 15
    weeks = weeks + 1
print(f"After {weeks} weeks Sam has {savings} pounds.")
