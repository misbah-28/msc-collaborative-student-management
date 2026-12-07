# Student Management System

students = []

def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    course = input("Enter course: ")

    student = {
        "Name": name,
        "Roll Number": roll_no,
        "Course": course
    }

    students.append(student)
    print("Student added successfully!")

def display_students():
    if not students:
        print("No student records found.")
    else:
        print("\nStudent Details:")
        for student in students:
            print(student)

print("STUDENT MANAGEMENT SYSTEM")
add_student()
display_students()