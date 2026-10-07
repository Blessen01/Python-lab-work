# accept a file name from the user and print extension of that
filename = input("Enter file: ")
extension = filename.split('.')[-1]
print("Extension:", extension)