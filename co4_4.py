class time:
    def __init__(self,h,m,s):
        self.hour=h
        self.minute=m
        self.second=s

    def __add__(self,other):
       h=self.hour+other.hour
       m=self.minute+other.minute
       s=self.second+other.second

   
       if s >= 60:
            m += 1
            s -= 60

       if m >= 60:
            h += 1
            m -= 60

       return time(h,m,s)

    def display(self):
         print(self.hour, ":", self.minute, ":", self.second)

t1=time(2,70,60)
t2=time(3,65,60)
t3=t1+t2
t1.display()
t2.display()
print("Sum of 2 time:")
t3.display()