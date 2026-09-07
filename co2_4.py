#Generate a list of 4 digit numbers in a given range with all digits even and their number is a perfect square

import math

for i in range(1000,10000):
    sqroot=int(math.sqrt(i))
    if sqroot*sqroot==i:
        if all(int(digit)%2==0 for digit in str(i)):
            print(i)