import unittest
from pathlib import Path

from xml_parser import (
    load_students,
    load_batches
)


class TestXMLParser(unittest.TestCase):

    def setUp(self):
        self.xml_path = (
            Path(__file__).resolve().parents[1]
            / "data"
            / "info.xml"
        )

    def test_students_are_loaded(self):
        students = load_students(
            self.xml_path
        )

        self.assertEqual(
            len(students),
            6
        )

        self.assertIn(
            "10000409",
            students
        )

    def test_batches_are_loaded(self):
        batches = load_batches(
            self.xml_path
        )

        self.assertEqual(
            len(batches),
            5
        )


if __name__ == "__main__":
    unittest.main()