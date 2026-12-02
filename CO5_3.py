import csv

with open("students.csv", "r") as file:
    rows = list(csv.reader(file))

print(rows)