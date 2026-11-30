"""Exercise 7: Settings

The file settings.json beside this one holds a program's settings, as an object with the keys
theme, font_size and runs. Load it, then:

1. Add 1 to runs.
2. Ask "Theme (light or dark): ". If the answer is light or dark, store it as the theme. Otherwise
   print "Keeping light", or whatever the theme was.
3. Save the settings back to settings.json, with indent=2.
4. Print the run number and the theme.

With the file that comes with this exercise, typing dark gives:

    Theme (light or dark): dark
    Run 1: dark theme

and typing blue gives:

    Theme (light or dark): blue
    Keeping light
    Run 1: light theme

Run it from this folder: cd into chapters/11-files/exercises, then run uv run ex07_settings.py.
Open settings.json afterwards to see what it saved.
"""

import json

# Write your program below this line.
