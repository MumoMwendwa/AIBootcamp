

"""
Understanding the _init_ / constructor method in Python OOP

A constructor in Python is a special method called __init__ that is automatically invoked 
when an object of a class is created. It is used to initialize the
 attributes of the object.
"""

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}. New balance is {self.balance}.")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds.")
        else:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance is {self.balance}.")

#Create an object of the class
account = BankAccount("Alice", 5000)
account.deposit(500)
account.withdraw(200)
account.withdraw(6000) #should show insufficient funds
account.withdraw(100)
