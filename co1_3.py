# Form a list of vowels selected from a given word
a=str(input("Enterb the word:"))
vow=[ x for x in a if x in 'aeiou']
print(vow)
print ("Vowels are:",vow)
  
# Generate positive list of numbers from a given list of integers
list=[1,2,3,-4,-5,8,9,-10]
li=[ x for x in list if x>0]
print(li)

#Square of n numbers
x=int(input("Enter the number:"))
square=[x**2 for x in range(1,x+1)]
print (square)
input("press enter to exit")

#List of ordinal values of each element t of a word
word="hello"
ordinal_values=[ord(char) for char in word]
print("ordinal values:",ordinal_values)