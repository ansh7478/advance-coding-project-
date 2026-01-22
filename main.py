"""
========================================
    STUDENT MANAGEMENT SYSTEM
----------------------------------------
Developed by: Anshveer Singh
Semester: 2nd Semester
Course: Software engineering
Technologies: Python, SQLite, JSON
========================================
"""

import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from database import connect_db, create_tables
from models.student import Student
from json_handler import export_to_json
from serializer import save_student_object

def add_student():
    sid = int(input("Enter student ID: "))
    name = input("Enter student name: ")
    age = int(input("Enter age: "))

    conn = connect_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO students VALUES (?, ?, ?)", (sid, name, age))
    conn.commit()
    conn.close()

    student = Student(sid, name, age)
    save_student_object(student)
    print(student.info())

    print("Student added successfully!")

def view_students():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()
    conn.close()

    students = []
    print("\n--- Students List ---")
    for row in rows:
        print(row)
        students.append({
            "id": row[0],
            "name": row[1],
            "age": row[2]
        })

    export_to_json(students, "students.json")

def update_student():
    sid = int(input("Enter student ID to update: "))
    name = input("Enter new name: ")
    age = int(input("Enter new age: "))

    conn = connect_db()
    cur = conn.cursor()
    cur.execute(
        "UPDATE students SET name=?, age=? WHERE id=?",
        (name, age, sid)
    )
    conn.commit()
    conn.close()

    print("Student updated successfully!")

def delete_student():
    sid = int(input("Enter student ID to delete: "))

    conn = connect_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM students WHERE id=?", (sid,))
    conn.commit()
    conn.close()

    print("Student deleted successfully!")

def add_course():
    cid = int(input("Enter course ID: "))
    name = input("Enter course name: ")

    conn = connect_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO courses VALUES (?, ?)", (cid, name))
    conn.commit()
    conn.close()

    print("Course added successfully!")

def enroll_student():
    sid = int(input("Enter student ID: "))
    cid = int(input("Enter course ID: "))

    conn = connect_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO enrollments VALUES (?, ?)", (sid, cid))
    conn.commit()
    conn.close()

    print("Student enrolled in course successfully!")

def menu():
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Add Course")
    print("6. Enroll Student in Course")
    print("7. Exit")

def main():
    create_tables()

    while True:
        menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            add_course()
        elif choice == "6":
            enroll_student()
        elif choice == "7":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    import gui

