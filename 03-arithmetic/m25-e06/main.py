import csv

total = 0

with open("points.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        total += int(row["points"])

print(total)