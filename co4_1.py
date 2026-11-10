class rectangle:
    def __init__(self,l,b):
        self.length=l
        self.breadth=b

    def area(self):
        return self.length*self.breadth

    def perimeter(self):
        return 2*(self.length+self.breadth)

r1=rectangle(4,5)
r2=rectangle(6,9)
print("Area of first rectagle=",r1.area())
print("Perimeter of rectangle1=",r1.perimeter())
print("\nArea of second rectangle=",r2.area())
print("Perimeter of rectangle2=",r2.perimeter())
if r1.area()<r2.area():
    print(r2.area())
else:
    print(r1.area())
