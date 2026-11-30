def test_prints_the_price_for_a_whole_number(run):
    run("ex02_ticket_price", typed="3\n").should_print("How many tickets? 3", "That's £24, please.")


def test_explains_a_bad_answer(run):
    run("ex02_ticket_price", typed="three\n").should_print(
        "How many tickets? three", "Please type a whole number, such as 3."
    )
