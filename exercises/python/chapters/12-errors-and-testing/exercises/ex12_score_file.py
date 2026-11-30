"""Exercise 12: Score file

scores.txt holds one test score per line, but some lines are wrong. Write a program that reads it
and prints the average of the valid scores. A valid score is a whole number from 0 to 100.

- Write a function parse_score(text) that returns the score as a whole number. It raises
  ValueError if the text isn't a whole number (int does this for you), and raises ValueError with
  the message "130 is not between 0 and 100" (with the score in it) if it's out of range.
- For each line that parse_score refuses, print "Skipped line ", the line number, a colon and the
  exception's message, and carry on with the next line.
- At the end, print the number of valid scores and their average. If there were none, print
  "No valid scores." instead.
- If scores.txt doesn't exist, print "scores.txt not found." instead.

With the scores.txt in this folder, the program prints:

    Skipped line 3: invalid literal for int() with base 10: 'abc'
    Skipped line 5: 130 is not between 0 and 100
    Average of 4 scores: 71.5

Run it from inside this folder:

    cd chapters/12-errors-and-testing/exercises
    uv run ex12_score_file.py
"""

# Write your program below this line.
