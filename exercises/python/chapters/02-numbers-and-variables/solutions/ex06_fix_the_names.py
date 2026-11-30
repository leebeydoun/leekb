"""Exercise 6: Fix the names (solution)

In the exercise file the program starts on line 12. Python reports the mistakes in this order:

1. Line 13: a name can't start with a digit, so 3tickets became three_tickets. Python reports this
   first because it reads 3tickets as a number with letters stuck to it, and it spots that while
   reading the characters, before it checks how the words on each line fit together.
2. Line 12: a name can't contain a space, so ticket price became ticket_price.
3. Line 14: capital and small letters count as different, so three_Tickets didn't match the name
   assigned on line 13. This is a NameError, a runtime error, so it's reported only once the
   other two are fixed.
"""

ticket_price = 12
three_tickets = ticket_price * 3
print("Cost of 3 tickets:", three_tickets)
