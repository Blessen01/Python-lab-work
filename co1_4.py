#count the occurence of each word in aline of text

li=input("Enter a line:")
words=li.split()
for word in set(words):
	print(word,";",words.count(word))















































