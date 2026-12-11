import csv
import os
from datetime import date

STUDENT_FILE = "students.csv"
ATTENDANCE_FILE = "attendance.csv"


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new = Node(data)

        if not self.head:
            self.head = new
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = new

    def display(self):
        temp = self.head

        while temp:
            s = temp.data

            print("\n------------------------")
            print("ID:", s[0])
            print("Name:", s[1])
            print("Department:", s[2])
            print("Semester:", s[3])

            temp = temp.next


def create_files():

    if not os.path.exists(STUDENT_FILE):
        with open(STUDENT_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(
                ["Student ID", "Name", "Department", "Semester"]
            )

    if not os.path.exists(ATTENDANCE_FILE):
        with open(ATTENDANCE_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(
                ["Student ID", "Date", "Status"]
            )


def load_students():

    students = []

    with open(STUDENT_FILE, "r", newline="") as f:

        reader = csv.reader(f)

        next(reader, None)

        for row in reader:

            if len(row) == 4:
                students.append(row)

    return students


def add_student():

    sid = input("Student ID: ").strip().upper()

    # Student ID Validation
    if not sid.startswith("STU") or not sid[3:].isdigit():
        print("\nInvalid Student ID!")
        print("Example: STU001")
        return

    students = load_students()

    for student in students:

        if student[0].strip().upper() == sid:
            print("\nStudent ID Already Exists!")
            return

    name = input("Name: ").strip()
    dept = input("Department: ").strip()

    sem = input("Semester (1-8): ").strip()

    # Semester Validation
    if not sem.isdigit():
        print("\nSemester must be a number!")
        return

    sem = int(sem)

    if sem < 1 or sem > 8:
        print("\nSemester must be between 1 and 8!")
        return

    for student in students:

        if student[1].strip().lower() == name.lower():
            print("\nStudent Already Added!")
            return

    with open(STUDENT_FILE, "a", newline="") as f:

        writer = csv.writer(f)

        writer.writerow(
            [sid, name, dept, sem]
        )

    print("\nStudent Added Successfully")

def view_students():

    students = load_students()

    if not students:
        print("\nNo Students Found")
        return

    students.sort(key=lambda x: x[0])

    ll = LinkedList()

    for student in students:
        ll.append(student)

    print("\n===== STUDENT RECORDS =====")

    ll.display()


def load_attendance():

    records = []

    with open(ATTENDANCE_FILE, "r", newline="") as f:

        reader = csv.reader(f)

        next(reader, None)

        for row in reader:

            if len(row) == 3:
                records.append(row)

    return records


def mark_attendance():

    students = load_students()

    if not students:
        print("\nNo Students Available")
        return

    today = str(date.today())

    print("\nDate:", today)

    for student in students:

        status = input(
            f"{student[1]} (P/A): "
        ).strip().upper()

        if status == "P":
            status = "Present"
        else:
            status = "Absent"

        with open(
            ATTENDANCE_FILE,
            "a",
            newline=""
        ) as f:

            writer = csv.writer(f)

            writer.writerow(
                [student[0], today, status]
            )

    print("\nAttendance Saved Successfully")


def view_attendance():

    records = load_attendance()

    if not records:
        print("\nNo Attendance Found")
        return

    print("\n===== ATTENDANCE RECORDS =====")

    for row in records:

        print("\n------------------------")
        print("Student ID :", row[0])
        print("Date       :", row[1])
        print("Status     :", row[2])


create_files()

while True:

    print("\n")
    print("=" * 40)
    print("COLLEGE ATTENDANCE SYSTEM")
    print("=" * 40)

    print("1. Add Student")
    print("2. View Students")
    print("3. Mark Attendance")
    print("4. View Attendance")
    print("5. Exit")

    choice = input("\nEnter Choice: ")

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
