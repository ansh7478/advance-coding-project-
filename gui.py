import tkinter as tk
import sqlite3
from tkinter import messagebox
from database import connect_db, create_tables

# ---------------- Functions ---------------- #

def add_student():
    try:
        sid = int(entry_id.get())
        name = entry_name.get()
        age = int(entry_age.get())
    except ValueError:
        messagebox.showerror("Error", "ID and Age must be numbers")
        return

    if name.strip() == "":
        messagebox.showerror("Error", "Name is required")
        return

    try:
        with connect_db() as conn:
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO students (id, name, age) VALUES (?, ?, ?)",
                (sid, name, age)
            )
    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Student ID already exists")
        return

    messagebox.showinfo("Success", "Student added successfully")
    clear_fields()


def view_students():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()
    conn.close()

    result = ""
    for row in rows:
        result += f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]}\n"

    messagebox.showinfo("Students", result if result else "No students found")


def update_student():
    try:
        sid = int(entry_id.get())
        name = entry_name.get()
        age = int(entry_age.get())
    except ValueError:
        messagebox.showerror("Error", "ID and Age must be numbers")
        return

    if name.strip() == "":
        messagebox.showerror("Error", "Name is required")
        return

    try:
        with connect_db() as conn:
            cur = conn.cursor()
            cur.execute(
                "UPDATE students SET name=?, age=? WHERE id=?",
                (name, age, sid)
            )

            if cur.rowcount == 0:
                messagebox.showerror("Error", "Student not found")
                return
    except Exception as e:
        messagebox.showerror("Database Error", str(e))
        return

    messagebox.showinfo("Success", "Student updated successfully")
    clear_fields()



def delete_student():
    try:
        sid = int(entry_id.get())
    except ValueError:
        messagebox.showerror("Error", "Enter valid Student ID")
        return

    if not messagebox.askyesno("Confirm", "Delete this student?"):
        return

    with connect_db() as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM students WHERE id=?", (sid,))
        if cur.rowcount == 0:
            messagebox.showerror("Error", "Student not found")
            return

    messagebox.showinfo("Success", "Student deleted successfully")
    clear_fields()


def clear_fields():
    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_age.delete(0, tk.END)

# ---------------- GUI Setup ---------------- #

create_tables()

root = tk.Tk()
root.title("Student Management System")
root.geometry("520x520")
root.config(bg="#2c3e50")

# Title
title = tk.Label(
    root,
    text="Student Management System",
    font=("Arial", 20, "bold"),
    bg="#2c3e50",
    fg="white"
)
title.pack(pady=20)

# Main Card Frame
card = tk.Frame(root, bg="white", bd=2, relief="groove")
card.pack(padx=20, pady=10, fill="both")

# Form Fields
def label(text):
    return tk.Label(card, text=text, bg="white", fg="#2c3e50",
                    font=("Arial", 11, "bold"))

label("Student ID").pack(pady=(20, 5))
entry_id = tk.Entry(card, font=("Arial", 11), width=30)
entry_id.pack()

label("Student Name").pack(pady=(15, 5))
entry_name = tk.Entry(card, font=("Arial", 11), width=30)
entry_name.pack()

label("Age").pack(pady=(15, 5))
entry_age = tk.Entry(card, font=("Arial", 11), width=30)
entry_age.pack()

# Buttons
btn_style = {
    "font": ("Arial", 11, "bold"),
    "width": 22,
    "bd": 0,
    "pady": 6
}

tk.Button(card, text="Add Student", bg="#27ae60",
          fg="white", command=add_student, **btn_style).pack(pady=8)

tk.Button(card, text="View Students", bg="#2980b9",
          fg="white", command=view_students, **btn_style).pack(pady=8)

tk.Button(card, text="Update Student", bg="#f39c12",
          fg="white", command=update_student, **btn_style).pack(pady=8)

tk.Button(card, text="Delete Student", bg="#c0392b",
          fg="white", command=delete_student, **btn_style).pack(pady=8)

tk.Button(card, text="Exit", bg="#7f8c8d",
          fg="white", command=root.destroy, **btn_style).pack(pady=20)

root.mainloop()
