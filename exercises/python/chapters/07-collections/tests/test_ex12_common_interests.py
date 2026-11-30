def test_two_shared_hobbies(run):
    run("ex12_common_interests", typed="chess music running\nmusic swimming chess\n").should_print(
        "Your hobbies: chess music running",
        "Their hobbies: music swimming chess",
        "In common: chess, music",
    )


def test_repeated_hobby_counts_once(run):
    run("ex12_common_interests", typed="art art cooking\nart\n").should_print(
        "Your hobbies: art art cooking", "Their hobbies: art", "In common: art"
    )


def test_nothing_shared(run):
    run("ex12_common_interests", typed="chess\nfootball\n").should_print(
        "Your hobbies: chess", "Their hobbies: football", "Nothing in common"
    )
