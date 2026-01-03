import sqlite3
# Create/connect to SQLite database
conn = sqlite3.connect('students.db')
cursor = conn.cursor()

# Create table
cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    grade TEXT
)
''')
conn.commit()
def add_student(name, age, grade):
    cursor.execute('INSERT INTO students (name, age, grade) VALUES (?, ?, ?)', (name, age, grade))
    conn.commit()
    print(f"Student {name} added successfully!")

# Example
add_student("Alice", 20, "A")
add_student("Bob", 21, "B")
def view_students():
    cursor.execute('SELECT * FROM students')
    rows = cursor.fetchall()
    for row in rows:
        print(row)

# Example
view_students()
def update_student(student_id, name=None, age=None, grade=None):
    if name:
        cursor.execute('UPDATE students SET name = ? WHERE id = ?', (name, student_id))
    if age:
        cursor.execute('UPDATE students SET age = ? WHERE id = ?', (age, student_id))
    if grade:
        cursor.execute('UPDATE students SET grade = ? WHERE id = ?', (grade, student_id))
    conn.commit()
    print(f"Student ID {student_id} updated successfully!")

# Example
update_student(1, grade="A+")
def delete_student(student_id):
    cursor.execute('DELETE FROM students WHERE id = ?', (student_id,))
    conn.commit()
    print(f"Student ID {student_id} deleted successfully!")

# Example
delete_student(2)
while True:
    print("\n1. Add Student\n2. View Students\n3. Update Student\n4. Delete Student\n5. Exit")
    choice = input("Enter choice: ")
    
    if choice == "1":
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        grade = input("Enter grade: ")
        add_student(name, age, grade)
    elif choice == "2":
        view_students()
    elif choice == "3":
        student_id = int(input("Enter student ID to update: "))
        name = input("Enter new name (or leave blank): ")
        age = input("Enter new age (or leave blank): ")
        grade = input("Enter new grade (or leave blank): ")
        update_student(student_id, name=name if name else None,
                       age=int(age) if age else None,
                       grade=grade if grade else None)
    elif choice == "4":
        student_id = int(input("Enter student ID to delete: "))
        delete_student(student_id)
    elif choice == "5":
        break
    else:
        print("Invalid choice!")
