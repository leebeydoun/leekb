"""Exercise 4: Teams (solution)"""

players = [
    {"name": "Priya", "team": "Falcons"},
    {"name": "Ali", "team": "Wolves"},
    {"name": "Sam", "team": "Owls"},
    {"name": "Tom", "team": "Falcons"},
    {"name": "Kate", "team": "Wolves"},
    {"name": "Mei", "team": "Owls"},
    {"name": "Jo", "team": "Falcons"},
    {"name": "Leo", "team": "Wolves"},
]

teams = {}
for player in players:
    team = player["team"]
    if team not in teams:
        teams[team] = []
    teams[team].append(player["name"])

for team in sorted(teams):
    names = teams[team]
    print(f"{team} ({len(names)}): {', '.join(names)}")
