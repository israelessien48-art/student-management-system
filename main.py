import sqlite3

# Connect to database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT
)
""")

conn.commit()

# Add student function
def add_student():
    name = input("Enter student name: ")
    age = int(input("Enter age: "))
    course = input("Enter course: ")

    cursor.execute(
        "INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
        (name, age, course)
    )

    conn.commit()
    print("Student added successfully!")

# View students function
def view_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    print("\nStudent Records:")
    for student in students:
        print(student)

# Update student function
def update_student():
    student_id = int(input("Enter student ID to update: "))
    new_course = input("Enter new course: ")

    cursor.execute(
        "UPDATE students SET course = ? WHERE id = ?",
        (new_course, student_id)
    )

    conn.commit()
    print("Student updated successfully!")

# Delete student function
def delete_student():
    student_id = int(input("Enter student ID to delete: "))

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    print("Student deleted successfully!")

# Search student function
def search_student():
    name = input("Enter student name to search: ")

    cursor.execute(
        "SELECT * FROM students WHERE name LIKE ?",
        ('%' + name + '%',)
    )

    results = cursor.fetchall()

    if results:
        print("\nSearch Results:")
        for student in results:
            print(student)
    else:
        print("No student found.")

# Main menu loop
while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        search_student()

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please try again.")

# Close database connection
conn.close()