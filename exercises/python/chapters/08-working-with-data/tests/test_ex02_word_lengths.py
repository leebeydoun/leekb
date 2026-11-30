def test_short_words_are_left_out(run):
    run("ex02_word_lengths", typed="The fox and the dog ran to a den\n").should_print(
        "Sentence: The fox and the dog ran to a den",
        "{'the': 3, 'fox': 3, 'and': 3, 'dog': 3, 'ran': 3, 'den': 3}",
        "[3]",
    )


def test_different_lengths(run):
    run("ex02_word_lengths", typed="Pack a Warm jumper and SOCKS\n").should_print(
        "Sentence: Pack a Warm jumper and SOCKS",
        "{'pack': 4, 'warm': 4, 'jumper': 6, 'and': 3, 'socks': 5}",
        "[3, 4, 5, 6]",
    )
