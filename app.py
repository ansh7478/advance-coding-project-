import streamlit as st
import sqlite3
import pandas as pd
from database import connect_db, create_tables

# ---------- Page Config ----------
st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Student Management System")

# ---------- Database ----------
create_tables()

def fetch_students():
    with connect_db() as conn:
        return pd.read_sql("SELECT * FROM students", conn)

# ---------- Sidebar ----------
menu = st.sidebar.radio(
    "Menu",
    ["Add Student", "View Students", "Update Student", "Delete Student"]
)

# ---------- Add Student ----------
if menu == "Add Student":
    st.subheader("➕ Add Student")

    sid = st.number_input("Student ID", min_value=1, step=1)
    name = st.text_input("Student Name")
    age = st.number_input("Age", min_value=1, max_value=120, step=1)

    if st.button("Add Student"):
        if name.strip() == "":
            st.error("Name is required")
        else:
            try:
                with connect_db() as conn:
                    cur = conn.cursor()
                    cur.execute(
                        "INSERT INTO students (id, name, age) VALUES (?, ?, ?)",
                        (sid, name, age)
                    )
                st.success("Student added successfully 🎉")
            except sqlite3.IntegrityError:
                st.error("Student ID already exists")

# ---------- View Students ----------
elif menu == "View Students":
    st.subheader("📋 Student List")

    df = fetch_students()
    if df.empty:
        st.info("No students found")
    else:
        st.dataframe(df, use_container_width=True)

# ---------- Update Student ----------
elif menu == "Update Student":
    st.subheader("✏️ Update Student")

    df = fetch_students()

    if df.empty:
        st.info("No students available")
    else:
        sid = st.selectbox("Select Student ID", df["id"])
        student = df[df["id"] == sid].iloc[0]

        name = st.text_input("Student Name", student["name"])
        age = st.number_input("Age", value=int(student["age"]), min_value=1)

        if st.button("Update Student"):
            with connect_db() as conn:
                cur = conn.cursor()
                cur.execute(
                    "UPDATE students SET name=?, age=? WHERE id=?",
                    (name, age, sid)
                )
            st.success("Student updated successfully ✅")

# ---------- Delete Student ----------
elif menu == "Delete Student":
    st.subheader("🗑️ Delete Student")

    df = fetch_students()

    if df.empty:
        st.info("No students available")
    else:
        sid = st.selectbox("Select Student ID", df["id"])

        if st.button("Delete Student"):
            with connect_db() as conn:
                cur = conn.cursor()
                cur.execute("DELETE FROM students WHERE id=?", (sid,))
            st.success("Student deleted successfully ❌")
