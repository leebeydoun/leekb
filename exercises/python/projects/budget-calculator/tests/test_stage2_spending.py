def test_the_worked_example(run):
    run("stage2_spending", typed="2150\n850\n210.50\n320\n95\n").should_print(
        "Monthly take-home pay (£): 2150",
        "Rent (£): 850",
        "Bills (£): 210.50",
        "Food (£): 320",
        "Transport (£): 95",
        "",
        "Monthly budget (£)",
        "Rent                850.00",
        "Bills               210.50",
        "Food                320.00",
        "Transport            95.00",
        "Total spending    1,475.50",
        "Left over           674.50",
    )


def test_a_tighter_budget(run):
    run("stage2_spending", typed="1600\n725.50\n180\n290.25\n120\n").should_print(
        "Monthly take-home pay (£): 1600",
        "Rent (£): 725.50",
        "Bills (£): 180",
        "Food (£): 290.25",
        "Transport (£): 120",
        "",
        "Monthly budget (£)",
        "Rent                725.50",
        "Bills               180.00",
        "Food                290.25",
        "Transport           120.00",
        "Total spending    1,315.75",
        "Left over           284.25",
    )
