import sqlite3

# Connect to the SQLite database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create the students table if it does not exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT
)
""")

conn.commit()

# Function to add a new student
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

# Function to display all students
def view_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    print("\nStudent Records:")
    for student in students:
        print(student)

# Function to update a student's course
def update_student():
    student_id = int(input("Enter student ID to update: "))
    new_course = input("Enter new course: ")

    cursor.execute(
        "UPDATE students SET course = ? WHERE id = ?",
        (new_course, student_id)
    )

    conn.commit()
    print("Student updated successfully!")

# Function to delete a student
def delete_student():
    student_id = int(input("Enter student ID to delete: "))

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    print("Student deleted successfully!")

# Function to search for students by name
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

# Function to display student statistics
# Uses COUNT and AVG aggregate SQL functions
def student_statistics():
    cursor.execute("SELECT COUNT(*), AVG(age) FROM students")
    stats = cursor.fetchone()

    print("\n===== Student Statistics =====")
    print("Total Students:", stats[0])

    if stats[1] is not None:
        print("Average Age:", round(stats[1], 2))
    else:
        print("Average Age: No data available")

# Main program loop
while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Student Statistics")
    print("7. Exit")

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
        student_statistics()

    elif choice == "7":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please try again.")

# Close the database connection
conn.close()