import csv
data=[{"id":101,"Name":"Arjun","grade":"A+" },
      {"id":102,"Name":"Ben","grade":"B"},
      {"id":103,"Name":"Hadhvaith","grade":"B+"}]
print(data)
with open("data.csv","w",newline="") as file:
    writter=csv.DictWriter(file,fieldnames=["id","Name","grade"])
    writter.writeheader()
    writter.writerows(data)
with open("data.csv","r",newline="") as file:
    rows=csv.reader(file)
    for i in file:
        print(i)