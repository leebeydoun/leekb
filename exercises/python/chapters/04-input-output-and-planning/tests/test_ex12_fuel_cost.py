def test_the_worked_example(run):
    run("ex12_fuel_cost", typed="120\n45\n1.45\n").should_print(
        "Journey length (miles): 120",
        "Miles per gallon: 45",
        "Fuel price per litre (£): 1.45",
        "Fuel needed: 12.1 litres",
        "Cost: £17.58",
    )


def test_a_longer_journey(run):
    run("ex12_fuel_cost", typed="300\n50\n1.5\n").should_print(
        "Journey length (miles): 300",
        "Miles per gallon: 50",
        "Fuel price per litre (£): 1.5",
        "Fuel needed: 27.3 litres",
        "Cost: £40.91",
    )
