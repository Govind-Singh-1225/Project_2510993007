import sqlite3

# Database Connection
def connect_db():
    return sqlite3.connect("students.db")


# Create Student Table
def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            course TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

    conn.commit()
    conn.close()


# CREATE - Add Student
def add_student(name, age, course, email):
    conn = connect_db()
    cursor = conn.cursor()

    try:
        # Check whether email already exists
        cursor.execute(
            "SELECT id FROM students WHERE email = ?",
            (email,)
        )

        existing_student = cursor.fetchone()

        if existing_student:
            return False

        # Insert new student
        cursor.execute("""
            INSERT INTO students (name, age, course, email)
            VALUES (?, ?, ?, ?)
        """, (name, age, course, email))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


# READ - Get All Students
def get_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students ORDER BY id")

    data = cursor.fetchall()

    conn.close()

    return data


# UPDATE - Update Student
def update_student(student_id, name, age, course, email):
    conn = connect_db()
    cursor = conn.cursor()

    try:
        # Check if another student uses the same email
        cursor.execute("""
            SELECT id FROM students
            WHERE email = ? AND id != ?
        """, (email, student_id))

        if cursor.fetchone():
            return False

        cursor.execute("""
            UPDATE students
            SET name = ?, age = ?, course = ?, email = ?
            WHERE id = ?
        """, (name, age, course, email, student_id))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


# DELETE - Delete Student
def delete_student(student_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    conn.close()