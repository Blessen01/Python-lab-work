#Write lambda functions to find area of square,rectangle and triangle

square = lambda a: a*a
rectangle= lambda l, b: l * b 
triangle= lambda b, h: 0.5 * b * h

s = float(input("\nEnter the side of square: "))
print("Area of square:", square(s))

l=float(input("\nEnter the length of rectangle: "))
b=float(input("Enter the breadth of rectangle: "))
print("Area of rectangle: ", rectangle(l,b))

b=float(input("\nEnter the base of traingle: "))
h=float(input("Enter the height of traiangle: "))
print("Area of trangle: ", triangle(b,h))
