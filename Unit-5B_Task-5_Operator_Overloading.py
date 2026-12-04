# Program to demonstrate Operator Overloading in Python

class Number:

    def __init__(self, value):
        self.value = value

    # Overloading + operator
    def __add__(self, other):
        return Number(self.value + other.value)

    # Display Method
    def display(self):
        print("Value:", self.value)


# Creating Objects
num1 = Number(10)
num2 = Number(20)

# Adding Objects using + operator
num3 = num1 + num2

# Displaying Results
print("First Number:")
num1.display()

print("Second Number:")
num2.display()

print("After Addition:")
num3.display()