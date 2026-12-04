# Program to demonstrate Method Overriding in Python

# Parent Class
class Animal:

    def sound(self):
        print("Animals make different sounds")


# Child Class
class Dog(Animal):

    # Overriding Parent Class Method
    def sound(self):
        print("Dog barks")


# Another Child Class
class Cat(Animal):

    # Overriding Parent Class Method
    def sound(self):
        print("Cat meows")


# Creating Objects
a1 = Animal()
d1 = Dog()
c1 = Cat()

# Calling Methods
print("Parent Class Method:")
a1.sound()

print("\nDog Class Method:")
d1.sound()

print("\nCat Class Method:")
c1.sound()