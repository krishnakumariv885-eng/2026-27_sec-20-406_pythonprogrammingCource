# Mini Application using Object-Oriented Programming
# Student Management System

class Student:

    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def display(self):
        print("\nStudent Details")
        print("Roll Number:", self.roll_no)
        print("Name:", self.name)
        print("Marks:", self.marks)

    def update_marks(self, marks):
        self.marks = marks
        print("Marks updated successfully!")


class StudentManagement:

    def __init__(self):
        self.students = []

    def add_student(self):
        roll_no = int(input("Enter Roll Number: "))
        name = input("Enter Student Name: ")
        marks = float(input("Enter Marks: "))

        student = Student(roll_no, name, marks)
        self.students.append(student)

        print("Student added successfully!")

    def display_students(self):
        if len(self.students) == 0:
            print("No student records found.")
        else:
            for student in self.students:
                student.display()

    def search_student(self):
        roll_no = int(input("Enter Roll Number to Search: "))

        for student in self.students:
            if student.roll_no == roll_no:
                student.display()
                return

        print("Student not found!")

    def update_student(self):
        roll_no = int(input("Enter Roll Number to Update: "))

        for student in self.students:
            if student.roll_no == roll_no:
                marks = float(input("Enter New Marks: "))
                student.update_marks(marks)
                return

        print("Student not found!")


# Main Program
app = StudentManagement()

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student Marks")
    print("5. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        app.add_student()

    elif choice == 2:
        app.display_students()

    elif choice == 3:
        app.search_student()

    elif choice == 4:
        app.update_student()

    elif choice == 5:
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Please Try Again.")