"""Stage 3: The full report

Make this program ask six questions, in this order:

    Monthly take-home pay (£): 
    Rent (£): 
    Bills (£): 
    Food (£): 
    Transport (£): 
    Savings goal (£): 

Work out the total spending and what's left over, as in stage 2. Then work out each line's share
of the pay as a percentage: the amount divided by the pay, times 100. Finally, work out how many
months it takes to reach the savings goal by saving everything that's left over each month: the
goal divided by the amount left over.

Print an empty line, then a table with three columns: the label left-aligned in 16 characters, the
amount right-aligned in 10 characters (commas, two decimal places), and the share right-aligned in
7 characters (one decimal place) followed by a % sign. Then print an empty line and one sentence
about the goal, with the number of months to one decimal place. If the user types 2150, 850,
210.50, 320, 95 and 3000, the whole run looks like this:

    Monthly take-home pay (£): 2150
    Rent (£): 850
    Bills (£): 210.50
    Food (£): 320
    Transport (£): 95
    Savings goal (£): 3000

    Item                Amount   Share
    Rent                850.00   39.5%
    Bills               210.50    9.8%
    Food                320.00   14.9%
    Transport            95.00    4.4%
    Total spending    1,475.50   68.6%
    Left over           674.50   31.4%

    Saving £674.50 a month reaches £3,000.00 in 4.4 months.

The heading row puts Item in 16 characters, Amount right-aligned in 10 and Share right-aligned
in 8, so that Share ends above the % signs.
"""

# Write your plan and your program below this line.
