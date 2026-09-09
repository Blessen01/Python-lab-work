# Count the number of characters(character frequency) in a string.

string=input("Enter a String:")
freq={}
for char in string:
    if char in freq:
        freq[char]+=1
    else:
        freq[char]=1

print("frequency:")
for char ,count in  freq.items():
    print(char,":",count)
