# Student Attendance Management System (Python)

A simple, menu-driven command-line project that manages student records
and daily attendance. No database or extra libraries needed — it uses
plain CSV files, so it runs with any standard Python 3 installation.

## How to Run

```
python attendance.py
```

On first run, it automatically creates a `data/` folder with:
- `students.csv` — list of students (roll number, name, course)
- `attendance.csv` — attendance log (date, roll number, name, status)

## Features / Menu Options

1. **Add Student** — register a student with roll number, name, course.
2. **View All Students** — prints the full student list in a table.
3. **Mark Attendance** — pick a date, enter P (Present) or A (Absent)
   for every student. Warns before overwriting an existing date.
4. **View Attendance by Date** — shows who was present/absent on a
   given date, with totals.
5. **View Student Attendance History** — shows one student's full
   record and their overall attendance percentage.
6. **Export Monthly Report** — generates a CSV summary (classes held,
   days present, attendance %) for every student in a chosen month.
7. **Exit**

## Example Session

```
1. Add Student
2. View All Students
3. Mark Attendance
4. View Attendance by Date
5. View Student Attendance History
6. Export Monthly Report
7. Exit

Enter your choice (1-7): 1
Roll number: 101
Name: Anitha R
Course: BCA
Student 'Anitha R' added successfully.
```

## Possible Extensions (if you want to expand the project)

- Replace CSV storage with SQLite (`sqlite3` module) for a database-driven version.
- Add a Tkinter GUI on top of the same logic.
- Add login for teacher/admin before marking attendance.
- Generate a graph of attendance trends using `matplotlib`.

## Project Structure

```
attendance_project/
├── attendance.py     # main program
├── README.md         # this file
└── data/             # auto-created on first run
    ├── students.csv
    ├── attendance.csv
    └── report_MM-YYYY.csv   # created when you export a report
```
