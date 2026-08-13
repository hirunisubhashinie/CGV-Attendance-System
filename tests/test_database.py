import unittest
import tempfile
from pathlib import Path

from database import (
    initialize_database,
    insert_students,
    insert_attendance,
    get_student_attendance
)


class TestDatabase(unittest.TestCase):

    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()

        self.database_path = (
            Path(self.temp_directory.name)
            / "test.db"
        )

        initialize_database(
            self.database_path
        )

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_insert_and_read_attendance(self):
        students = {
            "10000409": {
                "index": "10000409",
                "name": "Test Student"
            }
        }

        insert_students(
            self.database_path,
            students
        )

        records = [
            {
                "student_index": "10000409",
                "present": True
            }
        ]

        insert_attendance(
            self.database_path,
            "2019-05-31",
            "sheet_01.jpeg",
            records
        )

        result = get_student_attendance(
            self.database_path,
            "10000409"
        )

        self.assertEqual(
            len(result),
            1
        )

        self.assertEqual(
            result[0]["present"],
            1
        )


if __name__ == "__main__":
    unittest.main()