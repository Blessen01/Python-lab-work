#prompt the user for a list of integers. For all values greater than 100 store 'over' instead

list=[]
num=int(input("Enter the number of values: "))
for i in range(num):
    value=int(input("Enter the numbers in list: "))
    list.append(value)
 
for i in range(len(list)):
    if list[i]>100:
        list[i]="over"
print(list)



