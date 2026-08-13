import sqlite3

def get_connection(database_path):
    """
    Create a connection to the SQLite database.
    """

    connection = sqlite3.connect(
        str(database_path)
    )
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database(database_path):
    connection = get_connection(database_path)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_index TEXT PRIMARY KEY,
            name TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_index TEXT NOT NULL,
            attendance_date TEXT NOT NULL,
            present INTEGER NOT NULL,
            image_file TEXT NOT NULL,
            UNIQUE(student_index, attendance_date),
            FOREIGN KEY(student_index)
            REFERENCES students(student_index)
        )
    """)

    connection.commit()
    connection.close()


def insert_students(database_path, students):
    connection = get_connection(database_path)
    cursor = connection.cursor()

    for student in students.values():
        cursor.execute("""
            INSERT OR REPLACE INTO students
            (student_index, name)
            VALUES (?, ?)
        """, (
            student["index"],
            student["name"]
        ))

    connection.commit()
    connection.close()


def insert_attendance(
    database_path,
    attendance_date,
    image_file,
    attendance_records
):
    connection = get_connection(database_path)
    cursor = connection.cursor()

    for record in attendance_records:
        cursor.execute("""
            INSERT OR REPLACE INTO attendance
            (
                student_index,
                attendance_date,
                present,
                image_file
            )
            VALUES (?, ?, ?, ?)
        """, (
            record["student_index"],
            attendance_date,
            int(record["present"]),
            image_file
        ))

    connection.commit()
    connection.close()


def get_student_attendance(
    database_path,
    student_index
):
    connection = get_connection(database_path)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            s.student_index,
            s.name,
            a.attendance_date,
            a.present,
            a.image_file
        FROM students s
        JOIN attendance a
        ON s.student_index = a.student_index
        WHERE s.student_index = ?
        ORDER BY a.attendance_date
    """, (student_index,))

    records = cursor.fetchall()
    connection.close()

    return records