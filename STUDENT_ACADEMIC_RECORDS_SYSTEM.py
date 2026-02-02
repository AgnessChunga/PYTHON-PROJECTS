# STUDENT ACADEMIC RECORD MANAGEMENT SYSTEM

students = {}

# Grade Calculation Function

def calculate_grade(avg):
    if avg >= 75:
        return "A"
    elif avg >= 65:
        return "B"
    elif avg >= 50:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"


# Add Student

def add_student():
    student_id = input("Enter Student ID: ")

    if student_id in students:
        print("Student already exists!")
        return

    name = input("Enter Full Name: ")
    class_name = input("Enter Class: ")

    subjects = {}

    for i in range(3):
        subject = input(f"Enter Subject {i+1}: ")
        mark = int(input("Enter Mark: "))
        subjects[subject] = mark

    students[student_id] = {
        "name": name,
        "class": class_name,
        "subjects": subjects
    }

    print("Student added successfully!")
# View All Students

def view_students():
    if not students:
        print("No students found.")
        return

    for sid, info in students.items():
        print(f"{sid} - {info['name']}")

# View Single Student Report

def view_report():
    student_id = input("Enter Student ID: ")

    if student_id not in students:
        print("Student not found!")
        return

    student = students[student_id]
    subjects = student["subjects"]

    total = sum(subjects.values())
    average = total / len(subjects)
    grade = calculate_grade(average)

    print("\nName:", student["name"])
    print("Class:", student["class"])
    print("Subjects:")

    for sub, mark in subjects.items():
        print(sub, ":", mark)

    print("Total:", total)
    print("Average:", round(average, 2))
    print("Grade:", grade)


# Update Mark

def update_marks():
    student_id = input("Enter Student ID: ")

    if student_id not in students:
        print("Student not found!")
        return

    subject = input("Enter Subject to Update: ")

    if subject not in students[student_id]["subjects"]:
        print("Subject not found!")
        return

    new_mark = int(input("Enter New Mark: "))
    students[student_id]["subjects"][subject] = new_mark

    print("Marks updated successfully!")

# Delete Students

def delete_student():
    student_id = input("Enter Student ID: ")

    if student_id in students:
        del students[student_id]
        print("Student deleted successfully!")
    else:
        print("Student not found!")


# Main Menu

def main():
    while True:
        print("\n===== STUDENT RECORD SYSTEM =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. View Student Report")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            view_report()
        elif choice == "4":
            update_marks()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

# Run program
main()
