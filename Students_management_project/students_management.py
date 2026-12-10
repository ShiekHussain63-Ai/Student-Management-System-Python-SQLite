#Student Management System - console app using Python + SQLite.

# Student Management System - console app using Python + SQLite

import sqlite3

DB_NAME = "students.db"


def get_connection():
    return sqlite3.connect(DB_NAME)




def init_db():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                id      INTEGER PRIMARY KEY AUTOINCREMENT,
                name    TEXT NOT NULL,
                age     INTEGER NOT NULL,
                course  TEXT NOT NULL,
                email   TEXT UNIQUE NOT NULL,
                grade   REAL
            )
            """
        )
    


init_db()



def add_students(name,age,course,email,grade):
    with get_connection() as conn:
        conn.execute(
            "insert into students (name,age,course,email,grade) VALUES(?,?,?,?,?)",
            (name,age,course,email,grade),
        )
    print("students added!")        

def view_students():
    with get_connection() as conn:
         rows = conn.execute("select * from students").fetchall()

    if not rows:
        print("no students found")
        return

    for row in rows:
        print(row)


def search_students(keyword):
    with get_connection() as conn:
        rows = conn.execute(
            "select * from students where name like ? or course like ? or email like ?",
            (f"%{keyword}%",f"%{keyword}%",f"%{keyword}%"),).fetchall()

    if not rows:
        print("students not found")
        return

    for row in rows:
        print(row)

def update_students(student_id, name, age, course, email, grade):
    with get_connection() as conn:
        cursor = conn.execute(
            "update students SET name= ?,age=?,course= ?,email= ?,grade= ? WHERE id= ?",
        ( name, age, course, email, grade,student_id),
    )
    if cursor==0:
        print("no student updated")
    else:
        print("student updated")



def delete_student(student_id):
    with get_connection() as conn:
        cursor = conn.execute(
            "delete from students where id= ?",
            (student_id,),
        )
    if cursor.rowcount ==0:
        print("student not fount")
    else:
        print("student deleted")

def main():
    init_db()

    while True:
        print("\n=== Student Management System ===")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Update student")
        print("5. Delete student")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Name: ")
            age = int(input("Age: "))
            course = input("Course: ")
            email = input("Email: ")
            grade = float(input("Grade: "))
            add_students(name, age, course, email, grade)

        elif choice == "2":
            view_students()

        elif choice == "3":
            keyword = input("Enter name, course or email to search: ")
            search_students(keyword)

        elif choice == "4":
            student_id = int(input("Student ID to update: "))
            name = input("New name: ")
            age = int(input("New age: "))
            course = input("New course: ")
            email = input("New email: ")
            grade = float(input("New grade: "))
            update_students(student_id, name, age, course, email, grade)

        elif choice == "5":
            student_id = int(input("Student ID to delete: "))
            confirm = input("Are you sure? (y/n): ")
            if confirm == "y":
                delete_student(student_id)
            else:
                print("Cancelled.")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, enter a number from 1 to 6.")


main()
