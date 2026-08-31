"""
Student Attendance Management System
-------------------------------------
A simple command-line project that manages student records and
daily attendance using CSV files for storage (no database needed).

Features:
    1. Add a new student
    2. View all students
    3. Mark attendance for a date
    4. View attendance for a date
    5. View a student's attendance history & percentage
    6. Export monthly attendance report to CSV
    7. Exit

Files created automatically:
    data/students.csv    -> roll_no, name, course
    data/attendance.csv  -> date, roll_no, name, status
"""

import csv
import os
from datetime import datetime

DATA_DIR = "data"
STUDENTS_FILE = os.path.join(DATA_DIR, "students.csv")
ATTENDANCE_FILE = os.path.join(DATA_DIR, "attendance.csv")


# ---------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------
def setup_files():
    """Create the data folder and CSV files with headers if missing."""
    os.makedirs(DATA_DIR, exist_ok=True)

    if not os.path.exists(STUDENTS_FILE):
        with open(STUDENTS_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["roll_no", "name", "course"])

    if not os.path.exists(ATTENDANCE_FILE):
        with open(ATTENDANCE_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["date", "roll_no", "name", "status"])


# ---------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------
def load_students():
    """Return list of student dicts."""
    with open(STUDENTS_FILE, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def student_exists(roll_no):
    return any(s["roll_no"] == roll_no for s in load_students())


def get_valid_date(prompt="Enter date (DD-MM-YYYY): "):
    while True:
        date_str = input(prompt).strip()
        try:
            datetime.strptime(date_str, "%d-%m-%Y")
            return date_str
        except ValueError:
            print("Invalid date format. Please use DD-MM-YYYY (e.g. 25-08-2026).")


# ---------------------------------------------------------------------
# Core features
# ---------------------------------------------------------------------
def add_student():
    print("\n--- Add New Student ---")
    roll_no = input("Roll number: ").strip()
    if student_exists(roll_no):
        print(f"A student with roll number '{roll_no}' already exists.\n")
        return

    name = input("Name: ").strip()
    course = input("Course (e.g. BCA/BCom/BBA): ").strip()

    if not roll_no or not name:
        print("Roll number and name cannot be empty.\n")
        return

    with open(STUDENTS_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([roll_no, name, course])

    print(f"Student '{name}' added successfully.\n")


def view_students():
    print("\n--- Student List ---")
    students = load_students()
    if not students:
        print("No students added yet.\n")
        return

    print(f"{'Roll No':<10}{'Name':<25}{'Course':<10}")
    print("-" * 45)
    for s in students:
        print(f"{s['roll_no']:<10}{s['name']:<25}{s['course']:<10}")
    print()


def mark_attendance():
    print("\n--- Mark Attendance ---")
    students = load_students()
    if not students:
        print("No students found. Please add students first.\n")
        return

    date_str = get_valid_date()

    # Prevent marking the same date twice
    with open(ATTENDANCE_FILE, newline="", encoding="utf-8") as f:
        existing = list(csv.DictReader(f))
    if any(row["date"] == date_str for row in existing):
        overwrite = input(
            f"Attendance for {date_str} already exists. Re-mark it? (y/n): "
        ).strip().lower()
        if overwrite != "y":
            print("Cancelled.\n")
            return
        # remove old entries for that date
        existing = [row for row in existing if row["date"] != date_str]
        with open(ATTENDANCE_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["date", "roll_no", "name", "status"])
            for row in existing:
                writer.writerow([row["date"], row["roll_no"], row["name"], row["status"]])

    print(f"\nMarking attendance for {date_str}. Enter P for Present, A for Absent.\n")

    records = []
    for s in students:
        while True:
            status = input(f"{s['name']} ({s['roll_no']}): ").strip().upper()
            if status in ("P", "A"):
                status = "Present" if status == "P" else "Absent"
                records.append([date_str, s["roll_no"], s["name"], status])
                break
            print("Please enter P or A.")

    with open(ATTENDANCE_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(records)

    print(f"\nAttendance for {date_str} saved successfully.\n")


def view_attendance_by_date():
    print("\n--- View Attendance by Date ---")
    date_str = get_valid_date()

    with open(ATTENDANCE_FILE, newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["date"] == date_str]

    if not rows:
        print(f"No attendance records found for {date_str}.\n")
        return

    present = sum(1 for r in rows if r["status"] == "Present")
    absent = sum(1 for r in rows if r["status"] == "Absent")

    print(f"\nAttendance for {date_str}:")
    print(f"{'Roll No':<10}{'Name':<25}{'Status':<10}")
    print("-" * 45)
    for r in rows:
        print(f"{r['roll_no']:<10}{r['name']:<25}{r['status']:<10}")
    print(f"\nTotal: {len(rows)}   Present: {present}   Absent: {absent}\n")


def student_attendance_history():
    print("\n--- Student Attendance History ---")
    roll_no = input("Enter roll number: ").strip()
    if not student_exists(roll_no):
        print("No student found with that roll number.\n")
        return

    with open(ATTENDANCE_FILE, newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["roll_no"] == roll_no]

    if not rows:
        print("No attendance records found for this student.\n")
        return

    total = len(rows)
    present = sum(1 for r in rows if r["status"] == "Present")
    percentage = (present / total) * 100

    print(f"\nAttendance history for {rows[0]['name']} ({roll_no}):")
    print(f"{'Date':<15}{'Status':<10}")
    print("-" * 25)
    for r in rows:
        print(f"{r['date']:<15}{r['status']:<10}")

    print(f"\nTotal classes: {total}   Present: {present}")
    print(f"Attendance percentage: {percentage:.2f}%\n")


def export_monthly_report():
    print("\n--- Export Monthly Report ---")
    month_year = input("Enter month and year (MM-YYYY): ").strip()
    try:
        datetime.strptime(month_year, "%m-%Y")
    except ValueError:
        print("Invalid format. Please use MM-YYYY (e.g. 08-2026).\n")
        return

    with open(ATTENDANCE_FILE, newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["date"][3:] == month_year]

    if not rows:
        print(f"No attendance records found for {month_year}.\n")
        return

    # Build summary: per student, count present/total
    summary = {}
    for r in rows:
        key = (r["roll_no"], r["name"])
        summary.setdefault(key, {"present": 0, "total": 0})
        summary[key]["total"] += 1
        if r["status"] == "Present":
            summary[key]["present"] += 1

    out_file = os.path.join(DATA_DIR, f"report_{month_year}.csv")
    with open(out_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["roll_no", "name", "classes_held", "present", "percentage"])
        for (roll_no, name), stats in summary.items():
            pct = (stats["present"] / stats["total"]) * 100
            writer.writerow([roll_no, name, stats["total"], stats["present"], f"{pct:.2f}"])

    print(f"Report exported to '{out_file}'.\n")


# ---------------------------------------------------------------------
# Menu
# ---------------------------------------------------------------------
def main_menu():
    setup_files()

    menu = """
========================================
   STUDENT ATTENDANCE MANAGEMENT SYSTEM
========================================
1. Add Student
2. View All Students
3. Mark Attendance
4. View Attendance by Date
5. View Student Attendance History
6. Export Monthly Report
7. Exit
"""
    while True:
        print(menu)
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            mark_attendance()
        elif choice == "4":
            view_attendance_by_date()
        elif choice == "5":
            student_attendance_history()
        elif choice == "6":
            export_monthly_report()
        elif choice == "7":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.\n")


if __name__ == "__main__":
    main_menu()
