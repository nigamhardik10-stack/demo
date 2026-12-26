



students = {}

def add_student():
    roll = input("Enter Roll Number: ")

    if roll in students:
        print("Student already exists!")
        return

    name = input("Enter Student Name: ")
    age = int(input("Enter Age: "))
    marks = float(input("Enter Marks: "))

    students[roll] = {
        "name": name,
        "age": age,
        "marks": marks
    }

    print("Student added successfully!")


def view_students():
    if not students:
        print("No student records found.")
        return

    for roll, details in students.items():
        print("\nRoll Number:", roll)
        print("Name:", details["name"])
        print("Age:", details["age"])
        print("Marks:", details["marks"])


def search_student():
    roll = input("Enter Roll Number to search: ")

    if roll in students:
        print("Student Found!")
        print(students[roll])
    else:
        print("Student not found.")


def update_student():
    roll = input("Enter Roll Number: ")

    if roll in students:
        students[roll]["name"] = input("Enter New Name: ")
        students[roll]["age"] = int(input("Enter New Age: "))
        students[roll]["marks"] = float(input("Enter New Marks: "))
        print("Student updated successfully!")
    else:
        print("Student not found.")


def delete_student():
    roll = input("Enter Roll Number to delete: ")

    if roll in students:
        del students[roll]
        print("Student deleted successfully!")
    else:
        print("Student not found.")


def calculate_average():
    if not students:
        print("No student records found.")
        return

    total = sum(s["marks"] for s in students.values())
    average = total / len(students)

    print("Average Marks:", average)


while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Average Marks")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        calculate_average()

    elif choice == "7":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Try again.")
