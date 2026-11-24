#create a base class student with attributes student name , age and a derived class sem1 (mark ) and derive another class result (grade ) and display all the details using method overriding?
class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def display(self):
        print("Name=",self.name)
        print("Age=",self.age)

class sem1(student):
    def __init__(self,name,age,mark):
        super().__init__(name,age)
        self.marks=mark

    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("Mark",self.marks)

class result(sem1):
    def __init__(self,name,age,mark,grade):
        super().__init__(name,age,mark)
        self.grade=grade

    def display(self):
         print("Name:",self.name)
         print("Age:",self.age)
         print("Mark:",self.marks)    
         print("Grade:",self.grade)

b=result("Aswin P",24,65,"B+")
b.display()
        