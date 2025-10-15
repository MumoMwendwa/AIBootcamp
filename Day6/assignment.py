"""
create a class student with attributes name, 
age, and grade.,list of courses list of units and method display
_info()
then create student objects print all their info using a loop
"""
class Student:
    def __init__(self, name, age, grade, courses, units):
        self.name = name
        self.age = age
        self.grade = grade
        self.courses = courses
        self.units = units

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Grade: {self.grade}")
        print(f"Courses: {', '.join(self.courses)}")
        print(f"Units: {', '.join(self.units)}")
        print("-" * 20)

# Create student objects
student1 = Student("Alice", 20, "Grade 10", ["Math", "Science"], ["Unit 1", "Unit 2"])
student2 = Student("Mark", 21, "Grade 11", ["History", "Art"], ["Unit 3", "Unit 4"])
student3 = Student("Charlie", 22, "Grade 12", ["Physics", "Chemistry"], ["Unit 5", "Unit 6"])

# Store students in a list
students = [student1, student2, student3]

# Print all student info using a loop
for student in students:
    student.display_info() 