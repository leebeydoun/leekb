"""Exercise 7: Settings (solution)"""

import json

with open("settings.json", encoding="utf-8") as file:
    settings = json.load(file)

settings["runs"] += 1
theme = input("Theme (light or dark): ")
if theme == "light" or theme == "dark":
    settings["theme"] = theme
else:
    print(f"Keeping {settings['theme']}")

# mode "w" replaces the old settings with the changed ones
with open("settings.json", "w", encoding="utf-8") as file:
    json.dump(settings, file, indent=2)

print(f"Run {settings['runs']}: {settings['theme']} theme")
