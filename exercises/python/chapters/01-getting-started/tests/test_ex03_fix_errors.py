def test_prints_the_ticket(run):
    run("ex03_fix_errors").should_print("Tickets: 2", "Seats: 14 and 15", "Enjoy the show!")
