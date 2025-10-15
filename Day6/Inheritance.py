"""
Inheritance in Python allows one class to borrow attributes
and methods from another class. 
This promotes code reusability and establishes a hierarchical relationship between classes.
"""
# Parent Class
class Animal:
    def speak(self):
        print ("Animal makes a sound")

# Child Class inheriting from Animal
class Dog(Animal):
    def speak(self):
        print("Woof woof!")

class Cat(Animal):
    def speak(self):
        print("Meow meow!")

class Cow(Animal):
    def speak(self):
        print("Moo Moo!")

# Create objects of the child classes
dog = Dog()
cat = Cat()
cow = Cow()

# Call the speak method from each object
dog.speak()  # Output: Woof woof!
cat.speak()  # Output: Meow meow!
cow.speak()  # Output: Moo Moo!
