# Program to demonstrate Polymorphism using Method Overriding

# Parent Class
class Shape:

    def area(self):
        print("Area of Shape")


# Child Class 1
class Rectangle(Shape):

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    # Method Overriding
    def area(self):
        return self.length * self.breadth


# Child Class 2
class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    # Method Overriding
    def area(self):
        return 3.14 * self.radius * self.radius


# Creating Objects
r1 = Rectangle(10, 5)
c1 = Circle(7)

# Demonstrating Polymorphism
print("Rectangle Area:", r1.area())
print("Circle Area:", c1.area())