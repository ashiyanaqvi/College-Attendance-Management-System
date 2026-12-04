import csv
import os
from datetime import date

STUDENT_FILE = "students.csv"
ATTENDANCE_FILE = "attendance.csv"


class Student:
    def __init__(self, student_id, name, department, semester):
        self.student_id = student_id
        self.name = name
        self.department = department
        self.semester = semester

    def to_list(self):
        return [
            self.student_id,
            self.name,
            self.department,
            self.semester
        ]


def create_files():

    if not os.path.exists(STUDENT_FILE):
        with open(STUDENT_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Student ID",
                "Name",
                "Department",
                "Semester"
            ])

    if not os.path.exists(ATTENDANCE_FILE):
        with open(ATTENDANCE_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Student ID",
                "Date",
                "Status"
            ])


def save_student(student):

    with open(STUDENT_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(student.to_list())


def load_students():

    students = []

    with open(STUDENT_FILE, "r") as file:

        reader = csv.reader(file)

        next(reader, None)

        for row in reader:
            students.append(row)

    return students


def save_attendance(student_id, current_date, status):

    with open(ATTENDANCE_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            student_id,
            current_date,
            status
        ])


def load_attendance():

    records = []

    with open(ATTENDANCE_FILE, "r") as file:

        reader = csv.reader(file)

        next(reader, None)

        for row in reader:
            records.append(row)

    return records


def add_student():

    print("\n=== ADD STUDENT ===")

    student_id = input("Student ID: ")
    name = input("Name: ")
    department = input("Department: ")
    semester = input("Semester: ")

    student = Student(
        student_id,
        name,
        department,
        semester
    )

    save_student(student)

    print("\n✅ Student Saved Successfully")


def view_students():

    students = load_students()

    if len(students) == 0:

        print("\nNo Students Found")
        input("\nPress Enter to continue...")
        return

    print("\n=== STUDENT RECORDS ===")

    for student in students:

        print("\n------------------------")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Department:", student[2])
        print("Semester:", student[3])

    input("\nPress Enter to continue...")


def mark_attendance():

    students = load_students()

    if len(students) == 0:

        print("\nNo Students Available")
        return

    today = str(date.today())

    for student in students:

        print("\n------------------------")
        print("ID:", student[0])
        print("Name:", student[1])

        status = input(
            "P = Present | A = Absent: "
        ).upper()

        if status == "P":

            save_attendance(
                student[0],
                today,
                "Present"
            )

        elif status == "A":

            save_attendance(
                student[0],
                today,
                "Absent"
            )

    print("\n✅ Attendance Saved")

    input("\nPress Enter to continue...")


def view_attendance():

    records = load_attendance()

    if len(records) == 0:

        print("\nNo Attendance Available")

        input("\nPress Enter to continue...")
        return

    print("\n=== ATTENDANCE RECORDS ===")

    for record in records:

        print("\n------------------------")
        print("Student ID:", record[0])
        print("Date      :", record[1])
        print("Status    :", record[2])

    input("\nPress Enter to continue...")


create_files()

while True:

    print("\n")
    print("=" * 50)
    print("COLLEGE ATTENDANCE MANAGEMENT SYSTEM")
    print("=" * 50)

    print("1. Add Student")
    print("2. View Students")
    print("3. Mark Attendance")
    print("4. View Attendance")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        add_student()

    elif choice == "2":

        view_students()

    elif choice == "3":

        mark_attendance()

    elif choice == "4":

        view_attendance()

    elif choice == "5":

        print("\nThank You!")
        break

    else:

        print("\nInvalid Choice")