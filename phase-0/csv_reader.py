import csv

scores = []

with open("students.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["name"], "-", row["course"], "-", row["score"])
        scores.append(int(row["score"]))

average = sum(scores) / len(scores)
print(f"\nAverage score: {average:.1f}")