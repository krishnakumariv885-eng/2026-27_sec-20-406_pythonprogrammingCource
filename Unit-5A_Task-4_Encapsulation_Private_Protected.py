# Program to demonstrate Encapsulation using Private and Protected Members

class Student:

    def __init__(self, name, age, marks):
        self.name = name          # Public variable
        self._age = age           # Protected variable
        self.__marks = marks      # Private variable

    # Method to display student details
    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self._age)
        print("Student Marks:", self.__marks)

    # Getter method to access private variable
    def get_marks(self):
        return self.__marks

    # Setter method to modify private variable
    def set_marks(self, marks):
        self.__marks = marks


# Creating an object
s1 = Student("Krishna", 20, 85)

print("Student Details:")
s1.display()

# Accessing protected variable
print("\nProtected Age:", s1._age)

# Accessing private variable using getter
print("Private Marks:", s1.get_marks())

# Modifying private variable using setter
s1.set_marks(95)

print("\nUpdated Marks:", s1.get_marks())