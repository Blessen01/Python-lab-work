import csv
f=open("students.csv", "r")
row=csv.reader(f)
for i in row:
    print(i)
f.close()