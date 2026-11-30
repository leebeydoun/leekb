"""Exercise 6: Cinema entry (solution)"""

rating = int(input("Film rating: "))
age = int(input("Your age: "))
if age >= rating:
    print("Enjoy the film.")
elif rating == 12:
    # only an under-age viewer of a 12 film reaches this question
    adult = input("Is an adult coming with you? (yes/no): ")
    if adult == "yes":
        print("Enjoy the film.")
    else:
        print("Sorry, this film isn't suitable.")
else:
    print("Sorry, this film isn't suitable.")
