"""Exercise 6: Sales totals (solution)"""

import csv

totals = {}
with open("sales.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        item = row["item"]
        amount = float(row["amount"])
        if item in totals:
            totals[item] += amount
        else:
            totals[item] = amount

with open("totals.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["item", "total"])
    writer.writeheader()
    for item in sorted(totals):
        writer.writerow({"item": item, "total": f"{totals[item]:.2f}"})

print(f"Wrote {len(totals)} items to totals.csv")
