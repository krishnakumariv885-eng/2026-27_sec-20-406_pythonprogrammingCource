# Program to demonstrate Instance, Class and Static Methods

class Student:

    school_name = "ABC College"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Instance Method
    def display(self):
        print("Student Name:", self.name)
        print("Marks:", self.marks)

    # Class Method
    @classmethod
    def display_school(cls):
        print("School Name:", cls.school_name)

    # Static Method
    @staticmethod
    def message():
        print("Welcome to Python Programming!")


# Creating an object
s1 = Student("Krishna", 90)

# Calling Instance Method
print("Instance Method:")
s1.display()

# Calling Class Method
print("\nClass Method:")
Student.display_school()

# Calling Static Method
print("\nStatic Method:")
Student.message()