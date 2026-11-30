"""Exercise 8: Check the contacts (solution)"""

import json

with open("contacts.json", encoding="utf-8") as file:
    contacts = json.load(file)

if not isinstance(contacts, list):
    print("contacts.json should hold a list")
else:
    position = 0
    good = 0
    for contact in contacts:
        position += 1
        # check it's a dictionary with both keys before looking at the values
        ok = isinstance(contact, dict) and "name" in contact and "phone" in contact
        if ok:
            ok = isinstance(contact["name"], str) and isinstance(contact["phone"], str)
        if ok:
            print(f"{contact['name']}: {contact['phone']}")
            good += 1
        else:
            print(f"Skipping contact {position}")
    print(f"{good} good, {position - good} skipped")
