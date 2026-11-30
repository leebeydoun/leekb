"""Exercise 8: Check the contacts

The file contacts.json beside this one should hold a list of contacts. A good contact is an object
with a name and a phone, and both are strings. Some entries in the file break those rules.

Load the file. If it doesn't hold a list, print "contacts.json should hold a list" and nothing else.
Otherwise go through the entries, counting from 1. Print each good contact's name and phone, and
report each bad one by its position. Finish with a count of each. With the file that comes with this
exercise, the program prints:

    Ada: 01632 960001
    Skipping contact 2
    Skipping contact 3
    Skipping contact 4
    Tim: 01632 960003
    2 good, 3 skipped

Run it from this folder: cd into chapters/11-files/exercises, then run uv run ex08_check_contacts.py.
"""

import json

# Write your program below this line.
