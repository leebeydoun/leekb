"""Exercise 10: Log summary (solution)"""

import csv
from pathlib import Path

total = 0
with open("summary.csv", "w", newline="", encoding="utf-8") as summary:
    writer = csv.writer(summary)
    writer.writerow(["file", "lines"])
    for path in sorted(Path("logs").glob("*.txt")):
        count = 0
        with open(path, encoding="utf-8") as log:
            for line in log:
                if line.strip() != "":
                    count += 1
        print(f"{path.name}: {count}")
        writer.writerow([path.name, count])
        total += count
print(f"Total: {total}")
