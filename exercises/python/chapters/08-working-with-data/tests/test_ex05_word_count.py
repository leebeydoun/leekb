def test_counts_each_word(run):
    run("ex05_word_count", typed="the cat saw The dog and the dog ran\n").should_print(
        "Text: the cat saw The dog and the dog ran",
        "and: 1",
        "cat: 1",
        "dog: 2",
        "ran: 1",
        "saw: 1",
        "the: 3",
    )


def test_one_word_many_times(run):
    run("ex05_word_count", typed="Go go GO\n").should_print("Text: Go go GO", "go: 3")
