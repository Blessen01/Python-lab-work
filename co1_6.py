# store a list of first names. Count the occurence of 'a' within the list

names=["Aby","Amal","Alen","Aaron"]
count=0
for name in names:
    count+=name.lower().count('a')
print(names)
print("A:",count)
