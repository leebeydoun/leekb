def test_word_count(load, expect):
    ex = load("ex11_word_stats")
    expect(ex.word_count("the cat sat"), 3, 'word_count("the cat sat")')
    expect(ex.word_count("hello"), 1, 'word_count("hello")')
    expect(ex.word_count(""), 0, 'word_count("")')


def test_longest_word(load, expect):
    ex = load("ex11_word_stats")
    expect(ex.longest_word("a banana and a pear"), "banana", 'longest_word("a banana and a pear")')
    expect(ex.longest_word("big red box"), "big", 'longest_word("big red box")')
    expect(ex.longest_word(""), "", 'longest_word("")')


def test_summary(load, expect):
    ex = load("ex11_word_stats")
    expect(ex.summary("an apple and a banana"), "5 words, longest: banana", 'summary("an apple and a banana")')
    expect(ex.summary("red fox"), "2 words, longest: red", 'summary("red fox")')
