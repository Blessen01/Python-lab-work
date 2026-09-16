#Generate all factors of a number

num=int(input("Enter the number: "))
print("Factors are:")
for i in range(1,num+1):
    if num % i == 0:
        print(i)
