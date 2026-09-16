#Display leap years

import datetime

current=datetime.datetime.now().year
n=int(input("Enter the ending year: "))
for year in range(current,n+1):
    if year % 4 == 0:
        print(year)