# Program to demonstrate Constructor (__init__) in Python

class Employee:

    # Constructor
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    # Method to display employee details
    def display(self):
        print("Employee Details")
        print("Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Salary:", self.salary)


# Creating objects
emp1 = Employee("Krishna", 101, 25000)
emp2 = Employee("Ravi", 102, 30000)

# Displaying details
emp1.display()

print()

emp2.display()