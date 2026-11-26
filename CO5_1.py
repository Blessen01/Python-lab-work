line= []
with open("sam.txt","r") as file:
    for lines in file:
        line.append(lines)
    print(line)