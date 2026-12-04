# Program to demonstrate Multiple and Multilevel Inheritance in Python

# Parent Class 1
class Father:

    def father_property(self):
        print("Father has a house")


# Parent Class 2
class Mother:

    def mother_property(self):
        print("Mother has gold")


# Multiple Inheritance
class Child(Father, Mother):

    def child_details(self):
        print("Child inherits properties from Father and Mother")


print("Multiple Inheritance:")
c1 = Child()
c1.father_property()
c1.mother_property()
c1.child_details()


# Multilevel Inheritance
class Grandfather:

    def grandfather_method(self):
        print("Grandfather is the oldest generation")


class Parent(Grandfather):

    def parent_method(self):
        print("Parent inherits from Grandfather")


class Son(Parent):

    def son_method(self):
        print("Son inherits from Parent")


print("\nMultilevel Inheritance:")
s1 = Son()
s1.grandfather_method()
s1.parent_method()
s1.son_method()