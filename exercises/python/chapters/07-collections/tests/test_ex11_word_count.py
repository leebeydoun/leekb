def test_counts_each_word(run):
    run("ex11_word_count", typed="The cat saw the dog and the cat ran\n").should_print(
        "Sentence: The cat saw the dog and the cat ran",
        "the: 3",
        "cat: 2",
        "saw: 1",
        "dog: 1",
        "and: 1",
        "ran: 1",
    )


def test_one_word_repeated(run):
    run("ex11_word_count", typed="Go go GO\n").should_print("Sentence: Go go GO", "go: 3")
