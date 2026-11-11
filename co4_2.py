class bank:
    def __init__(self):
      self.balance=0
      print("Welcome to the Bank")

    def deposit(self):
       amount=float(input("Enter the amount to be Deposited:"))
       self.balance += amount
       print("Amount Deposited:",amount)

    def withdraw(self):
       amount=float(input("Enter the amount to be Withdrawn:"))
       if self.balance>=amount:
          self.balance-=amount
          print("Amount Withdrawn:",amount)
       else:
          print("Insufficient Balance")

    def display(self):
       print("Net available balance=",self.balance)

acc1=bank()
acc1.deposit()
acc1.withdraw()
acc1.display()