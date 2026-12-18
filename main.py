
import json
import csv

class InvalidDataError(Exception):
    pass

class Student:
    def __init__(self, student_id, name, department, marks):
        if not name or marks < 0 or marks > 100:
            raise InvalidDataError("Invalid student details")

        self.student_id = student_id
        self.name = name
        self.department = department
        self.marks = marks

    def display(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "department": self.department,
            "marks": self.marks
        }

class CollegeManagement:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def save_json(self):
        data = [s.display() for s in self.students]
        with open("students.json", "w") as file:
            json.dump(data, file, indent=4)

    def save_csv(self):
        with open("students.csv", "w", newline="") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["id", "name", "department", "marks"]
            )
            writer.writeheader()
            for student in self.students:
                writer.writerow(student.display())

    def show_students(self):
        for student in self.students:
            print(student.display())


if __name__ == "__main__":
    college = CollegeManagement()

    try:
        s1 = Student(1, "Arun", "CSE", 85)
        s2 = Student(2, "Priya", "IT", 90)

        college.add_student(s1)
        college.add_student(s2)

        college.show_students()
        college.save_json()
        college.save_csv()

        print("Data saved successfully!")

    except InvalidDataError as error:
        print("Error:", error)
