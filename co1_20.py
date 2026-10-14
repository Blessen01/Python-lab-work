# from a list of integers, create a list  removing even numbers

num = [1, 2, 3, 4, 5, 6, 7, 8]
evennum = [num for num in num if num % 2 != 0]
print(evennum)  

numbers = list(map(int, input("Enter numbers: ").split(',')))
result = [x for x in numbers if x % 2 != 0]
print(result)