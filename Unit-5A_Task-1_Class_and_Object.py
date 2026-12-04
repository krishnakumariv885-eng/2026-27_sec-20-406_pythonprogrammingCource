# Program to demonstrate Class and Object in Python

# Creating a class
class Student:

    # Method to initialize student details
    def __init__(self, name, roll_no, age):
        self.name = name
        self.roll_no = roll_no
        self.age = age

    # Method to display student details
    def display(self):
        print("Student Details")
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Age:", self.age)


# Creating an object of Student class
student1 = Student("Krishna", 101, 20)

# Calling the display method
student1.display()