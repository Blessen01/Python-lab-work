#Print all colors from color-list1 not contained in color-list2
li1=input("Enter the color in list1:").split(",")
li2=input("Enter the color in list2:").split(",")
result = [x for x in li1 if x not in li2]
print("Result set:",result)
