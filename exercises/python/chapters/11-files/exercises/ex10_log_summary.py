"""Exercise 10: Log summary

The logs folder beside this file holds one .txt file per day, plus a readme.md to ignore. For each
.txt file, in alphabetical order, count the lines that aren't blank, then print the file's name and
its count. Then print the total. Also write the counts to summary.csv, with the columns file and
lines. With the files that come with this exercise, the program prints:

    mon.txt: 3
    tue.txt: 2
    wed.txt: 1
    Total: 6

and summary.csv holds:

    file,lines
    mon.txt,3
    tue.txt,2
    wed.txt,1

Run it from this folder: cd into chapters/11-files/exercises, then run uv run ex10_log_summary.py.
"""

import csv
from pathlib import Path

# Write your program below this line.
