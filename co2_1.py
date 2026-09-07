#write program for finding factorial of number
num=int(input("enter the number:"))
factorial=1
for i in range(1,num+1):
    factorial=factorial*i
print("the factorial of is",factorial)