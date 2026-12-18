
import unittest
import os
import json
import csv
import tempfile

from main import Student, CollegeManagement, InvalidDataError


class TestCollegeManagement(unittest.TestCase):

    def setUp(self):
        self.college = CollegeManagement()
        self.student = Student(1, "Arun", "CSE", 85)

    def test_student_creation(self):
        self.assertEqual(self.student.name, "Arun")
        self.assertEqual(self.student.marks, 85)

    def test_student_display(self):
        data = self.student.display()
        self.assertEqual(data["department"], "CSE")

    def test_invalid_student(self):
        with self.assertRaises(InvalidDataError):
            Student(2, "", "IT", 90)

    def test_invalid_marks(self):
        with self.assertRaises(InvalidDataError):
            Student(3, "Ravi", "CSE", 120)

    def test_add_student(self):
        self.college.add_student(self.student)
        self.assertEqual(len(self.college.students), 1)

    def test_save_json(self):
        self.college.add_student(self.student)
        with tempfile.TemporaryDirectory() as folder:
            old_dir = os.getcwd()
            try:
                os.chdir(folder)
                self.college.save_json()
                with open("students.json") as file:
                    data = json.load(file)
                self.assertEqual(data[0]["name"], "Arun")
            finally:
                os.chdir(old_dir)

    def test_save_csv(self):
        self.college.add_student(self.student)
        with tempfile.TemporaryDirectory() as folder:
            old_dir = os.getcwd()
            try:
                os.chdir(folder)
                self.college.save_csv()
                with open("students.csv") as file:
                    data = list(csv.DictReader(file))
                self.assertEqual(data[0]["name"], "Arun")
            finally:
                os.chdir(old_dir)


if __name__ == "__main__":
    unittest.main()
