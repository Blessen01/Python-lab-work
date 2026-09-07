#generate fibonnaci series of n terms

first=0
second=1
num=int(input("enter the number:"))
for i in range(0,num):
    print(first)
    next=first+second
    first=second
    second=next