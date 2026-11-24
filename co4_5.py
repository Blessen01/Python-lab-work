class publisher:
    def __init__(self,name):
        self.name=name

    def display(self):
        print ("Publisher:",self.name)

class book(publisher):
    def __init__(self,name,title,author):
      super().__init__(name)
      self.title = title
      self.author = author

    def display(self):
        print("Publisher:",self.name)
        print("Title:",self.title)
        print("Author:",self.author)

class python(book):
    def __init__(self, name, title, author,price,pages):
        super().__init__(name, title, author)
        self.price=price
        self.page=pages
    def display(self):
        print("Publisher:",self.name)
        print("Title:",self.title)
        print("Author:",self.author)
        print("Price:",self.price)
        print("No. of Pages:",self.page)

b=python("DSMC","Technology Growth","Adhvaith Anil",600,1050)
b.display()