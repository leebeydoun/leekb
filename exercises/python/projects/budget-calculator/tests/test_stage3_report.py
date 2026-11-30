def test_the_worked_example(run):
    run("stage3_report", typed="2150\n850\n210.50\n320\n95\n3000\n").should_print(
        "Monthly take-home pay (£): 2150",
        "Rent (£): 850",
        "Bills (£): 210.50",
        "Food (£): 320",
        "Transport (£): 95",
        "Savings goal (£): 3000",
        "",
        "Item                Amount   Share",
        "Rent                850.00   39.5%",
        "Bills               210.50    9.8%",
        "Food                320.00   14.9%",
        "Transport            95.00    4.4%",
        "Total spending    1,475.50   68.6%",
        "Left over           674.50   31.4%",
        "",
        "Saving £674.50 a month reaches £3,000.00 in 4.4 months.",
    )


def test_a_tighter_budget(run):
    run("stage3_report", typed="1600\n725.50\n180\n290.25\n120\n1000\n").should_print(
        "Monthly take-home pay (£): 1600",
        "Rent (£): 725.50",
        "Bills (£): 180",
        "Food (£): 290.25",
        "Transport (£): 120",
        "Savings goal (£): 1000",
        "",
        "Item                Amount   Share",
        "Rent                725.50   45.3%",
        "Bills               180.00   11.2%",
        "Food                290.25   18.1%",
        "Transport           120.00    7.5%",
        "Total spending    1,315.75   82.2%",
        "Left over           284.25   17.8%",
        "",
        "Saving £284.25 a month reaches £1,000.00 in 3.5 months.",
    )
