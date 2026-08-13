# Student Record Management System
# This version contains security weaknesses for review.

students = []

ADMIN_PASSWORD = "admin123"


def add_student():
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    course = input("Enter course: ")

    students.append({
        "name": name,
        "age": age,
        "course": course
    })

    print("Student added successfully.")


def view_students():
    for student in students:
        print(student)


def admin_login():
    password = input("Enter admin password: ")

    if password == ADMIN_PASSWORD:
        print("Login successful.")
    else:
        print("Invalid password.")


def calculate():
    expression = input("Enter calculation: ")
    result = eval(expression)
    print("Result:", result)


print("===== STUDENT MANAGEMENT SYSTEM =====")

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Admin Login")
    print("4. Calculator")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        admin_login()
    elif choice == "4":
        calculate()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")