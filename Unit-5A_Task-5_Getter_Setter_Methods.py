# Program to demonstrate Getter and Setter Methods

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    # Getter Method
    def get_marks(self):
        return self.__marks

    # Setter Method
    def set_marks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks
            print("Marks updated successfully!")
        else:
            print("Invalid marks! Enter marks between 0 and 100.")

    # Display Method
    def display(self):
        print("Student Name:", self.name)
        print("Student Marks:", self.__marks)


# Creating an object
s1 = Student("Krishna", 85)

# Display original details
print("Original Student Details:")
s1.display()

# Using Getter Method
print("\nGetter Method:")
print("Marks:", s1.get_marks())

# Using Setter Method
print("\nSetter Method:")
s1.set_marks(95)

# Display updated details
print("\nUpdated Student Details:")
s1.display()