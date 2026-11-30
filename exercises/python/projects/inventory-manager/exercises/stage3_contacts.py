"""Stage 3: Contacts book

Write a second program, for the shop's contacts. It keeps one record per person in the list below,
each a dictionary with the keys "name", "phone" and "city". It shows this menu until the user quits:

    (an empty line)
    1. Add a contact
    2. Search by name
    3. List by city
    4. Quit
    Choose 1 to 4:

1 asks "Name: " and removes spaces from both ends. If the name is empty, print "A contact needs a
name." If a contact already has that name, ignoring capitals, print "Ada is already a contact."
with the name typed. In both cases go back to the menu. Otherwise ask "Phone: " and "City: ", store
the city with .title(), add the record and print "Added Ada."

2 asks "Name contains: " and prints every contact whose name contains that text, ignoring capitals,
in the order they were added, as in "Ada King, 01632 960001, York". If none match, print "No
contacts match."

3 groups the contacts by city. It prints one line per city, in alphabetical order, giving the number
of contacts in brackets and their names in alphabetical order, ignoring capitals:

    Leeds (2): ben Ross, Cy Moss
    York (1): Ada King

With no contacts, it prints "No contacts yet."

4 prints "Goodbye." and ends the program. Any other answer prints "Please choose a number from 1
to 4."
"""

contacts = []

# Write your menu loop below this line.
