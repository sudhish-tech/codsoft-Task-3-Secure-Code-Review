import os
from dotenv import load_dotenv

load_dotenv()

ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")

students = []


def add_student():
    name = input("Enter student name: ").strip()

    while True:
        age = input("Enter student age: ").strip()

        if age.isdigit() and 1 <= int(age) <= 100:
            age = int(age)
            break
        else:
            print("Please enter a valid age between 1 and 100.")

    course = input("Enter course: ").strip()

    if not name or not course:
        print("Name and course cannot be empty.")
        return

    students.append({
        "name": name,
        "age": age,
        "course": course
    })

    print("Student added successfully.")


def view_students():
    if not students:
        print("No student records found.")
        return

    print("\n===== STUDENT RECORDS =====")

    for student in students:
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])
        print("---------------------------")


def admin_login():
    password = input("Enter admin password: ")

    if password == ADMIN_PASSWORD:
        print("Login successful.")
    else:
        print("Invalid password.")


def calculator():
    try:
        number1 = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ")
        number2 = float(input("Enter second number: "))

        if operator == "+":
            result = number1 + number2
        elif operator == "-":
            result = number1 - number2
        elif operator == "*":
            result = number1 * number2
        elif operator == "/":
            if number2 == 0:
                print("Cannot divide by zero.")
                return
            result = number1 / number2
        else:
            print("Invalid operator.")
            return

        print("Result:", result)

    except ValueError:
        print("Please enter valid numbers.")


print("===== SECURE STUDENT MANAGEMENT SYSTEM =====")

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Admin Login")
    print("4. Calculator")
    print("5. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        admin_login()
    elif choice == "4":
        calculator()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please select 1-5.")