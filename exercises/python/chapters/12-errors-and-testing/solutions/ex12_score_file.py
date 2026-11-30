"""Exercise 12: Score file (solution)"""


def parse_score(text):
    score = int(text)
    if score < 0 or score > 100:
        raise ValueError(f"{score} is not between 0 and 100")
    return score


try:
    with open("scores.txt") as file:
        lines = file.read().splitlines()
except FileNotFoundError:
    print("scores.txt not found.")
else:
    scores = []
    number = 0
    for line in lines:
        number = number + 1
        try:
            scores.append(parse_score(line))
        except ValueError as error:
            print(f"Skipped line {number}: {error}")
    if len(scores) == 0:
        print("No valid scores.")
    else:
        print(f"Average of {len(scores)} scores: {sum(scores) / len(scores)}")
