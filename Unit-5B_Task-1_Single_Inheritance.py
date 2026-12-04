# Program to demonstrate Single Inheritance in Python

# Parent Class
class Animal:

    def eat(self):
        print("Animal is eating")


# Child Class
class Dog(Animal):

    def bark(self):
        print("Dog is barking")


# Creating an object of Child Class
d1 = Dog()

# Calling Parent Class Method
d1.eat()

# Calling Child Class Method
d1.bark()