def test_prints_the_list_with_tabs(run):
    run("ex06_price_list").should_print("Tea\t2.50", "Coffee\t2.80", "Cake\t3.20")
