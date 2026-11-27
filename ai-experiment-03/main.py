"""Experiment 3: Menu-driven student information management."""

students = {}

def add_student():
    roll = input("Enter roll number: ")
    name = input("Enter student name: ")
    department = input("Enter department: ")
    students[roll] = {"name": name, "department": department}
    print("Student added successfully.")

def view_students():
    if not students:
        print("No student records found.")
        return
    print("\n--- Student Records ---")
    for roll, details in students.items():
        print(f"Roll No: {roll} | Name: {details['name']} | Department: {details['department']}")

def search_student():
    roll = input("Enter roll number to search: ")
    if roll in students:
        details = students[roll]
        print(f"Roll No: {roll} | Name: {details['name']} | Department: {details['department']}")
    else:
        print("Student not found.")

def delete_student():
    roll = input("Enter roll number to delete: ")
    if students.pop(roll, None) is not None:
        print("Student deleted successfully.")
    else:
        print("Student not found.")

while True:
    print("\n1. Add Student\n2. View Students\n3. Search Student\n4. Delete Student\n5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Try again.")
