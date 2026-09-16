# Accept a list of words and return length of the longest word

li=[]
num=int(input("Enter the number of words: "))
for i in range (num):
    word=input("Enter the words: ")
    li.append(word)
print(li)
length=0
longword=""
for i in li:
    if len(i)>length:
        length=len(i)
        longword=i
print(longword)
print(length)

