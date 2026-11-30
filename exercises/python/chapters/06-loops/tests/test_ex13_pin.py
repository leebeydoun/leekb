def test_lets_in_the_right_pin_first_time(run):
    run("ex13_pin", typed="4321\n").should_print("PIN: 4321", "Welcome!")


def test_lets_in_the_right_pin_after_a_mistake(run):
    run("ex13_pin", typed="1234\n4321\n").should_print(
        "PIN: 1234", "Wrong PIN.", "PIN: 4321", "Welcome!"
    )


def test_locks_after_three_wrong_pins(run):
    run("ex13_pin", typed="1111\n2222\n3333\n4321\n").should_print(
        "PIN: 1111",
        "Wrong PIN.",
        "PIN: 2222",
        "Wrong PIN.",
        "PIN: 3333",
        "Wrong PIN.",
        "Card locked.",
    )
