line=[ ]
with open("sam.txt","r") as f1,open("odd.txt","w") as f2:
    count=1
    for lines in f1:
        if count%2!=0:
            f2.write(lines)
        count=count+1
print("Odd line Copied")