# Accept an integer n and compute n+nn+nnn

n = input("Enter n: ")
result = int(n) + int(n * 2) + int(n * 3)
print(result)