"""Stage 3: Contacts book (solution)"""

contacts = []

while True:
    print()
    print("1. Add a contact")
    print("2. Search by name")
    print("3. List by city")
    print("4. Quit")
    choice = input("Choose 1 to 4: ").strip()

    if choice == "1":
        name = input("Name: ").strip()
        names = [contact["name"].lower() for contact in contacts]
        if name == "":
            print("A contact needs a name.")
        elif name.lower() in names:
            print(f"{name} is already a contact.")
        else:
            phone = input("Phone: ").strip()
            city = input("City: ").strip().title()
            contacts.append({"name": name, "phone": phone, "city": city})
            print(f"Added {name}.")
    elif choice == "2":
        text = input("Name contains: ").strip().lower()
        matches = [contact for contact in contacts if text in contact["name"].lower()]
        if len(matches) == 0:
            print("No contacts match.")
        for contact in matches:
            print(f"{contact['name']}, {contact['phone']}, {contact['city']}")
    elif choice == "3":
        if len(contacts) == 0:
            print("No contacts yet.")
        cities = {}
        for contact in contacts:
            city = contact["city"]
            if city not in cities:
                cities[city] = []
            cities[city].append(contact["name"])
        for city in sorted(cities):
            names = sorted(cities[city], key=str.lower)
            print(f"{city} ({len(names)}): {', '.join(names)}")
    elif choice == "4":
        print("Goodbye.")
        break
    else:
        print("Please choose a number from 1 to 4.")
