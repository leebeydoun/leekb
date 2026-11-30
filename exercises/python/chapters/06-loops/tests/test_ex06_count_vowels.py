def test_counts_vowels(run):
    run("ex06_count_vowels", typed="Hello World\n").should_print(
        "Type a sentence: Hello World", "That has 3 vowels."
    )


def test_counts_capital_vowels_too(run):
    run("ex06_count_vowels", typed="Programming is FUN\n").should_print(
        "Type a sentence: Programming is FUN", "That has 5 vowels."
    )


def test_counts_none(run):
    run("ex06_count_vowels", typed="Rhythm\n").should_print(
        "Type a sentence: Rhythm", "That has 0 vowels."
    )
