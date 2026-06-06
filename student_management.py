import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY,
    name TEXT,
    branch TEXT,
    marks INTEGER
)
""")

conn.commit()

def add_student():
    id = int(input("Enter ID: "))
    name = input("Enter Name: ")
    branch = input("Enter Branch: ")
    marks = int(input("Enter Marks: "))

    cursor.execute(
        "INSERT INTO students VALUES (?, ?, ?, ?)",
        (id, name, branch, marks)
    )

    conn.commit()
    print("Student Added Successfully!")

def view_students():
    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    for student in students:
        print(student)
def delete_student():
    id = int(input("Enter Student ID to delete: "))

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (id,)
    )

    conn.commit()
    print("Student Deleted Successfully!")
def search_student():
    id = int(input("Enter Student ID: "))

    cursor.execute(
        "SELECT * FROM students WHERE id=?",
        (id,)
    )

    student = cursor.fetchone()

    if student:
        print(student)
    else:
        print("Student not found!")

while True:

    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Search Student")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        delete_student()
    elif choice == "4":
        search_student()
        
    elif choice == "5":
        break