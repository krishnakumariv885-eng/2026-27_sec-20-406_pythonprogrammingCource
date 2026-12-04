# Program to demonstrate Abstraction using ABC in Python

from abc import ABC, abstractmethod

# Abstract Class
class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

# Child Class 1
class Rectangle(Shape):

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

# Child Class 2
class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

# Creating Objects
r1 = Rectangle(10, 5)
c1 = Circle(7)

# Displaying Areas
print("Rectangle Area:", r1.area())
print("Circle Area:", c1.area())