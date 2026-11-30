def test_guest_on_the_list(run):
    run("ex03_guest_list", typed="Yusuf\n").should_print("Name: Yusuf", "Welcome, Yusuf!")


def test_guest_not_on_the_list(run):
    run("ex03_guest_list", typed="Sam\n").should_print(
        "Name: Sam", "Sorry, Sam isn't on the list."
    )
