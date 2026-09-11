#Count the Number of Characteristics in a String

st=input("Enter the String:")
dict={}
for i in st:
    if i in dict:
        dict[i]+=1
    else:
        dict[i]=1
print("Frequency of the String:",dict)