import csv
from student import Student

class StudentManager:
    def __init__(self, filename="students.csv"):
        self.filename = filename

    def add_student(self, student):
        if self.student_exists(student.student_id):
            print("Student ID already exists!")
            return

        with open(self.filename, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(student.to_list())
        print("Student added successfully")

    def student_exists(self, student_id):
        try:
            with open(self.filename, "r") as file:
                reader = csv.reader(file)
                for row in reader:
                    if row and row[0] == student_id:
                        return True
        except FileNotFoundError:
            return False
        return False

    def list_students(self):
        try:
            with open(self.filename, "r") as file:
                reader = csv.reader(file)
                print("\nID | Name | Age | Grade")
                print("-" * 30)
                for row in reader:
                    print(" | ".join(row))
        except FileNotFoundError:
            print("No records found")

    def delete_student(self, student_id):
        rows = []
        found = False

        with open(self.filename, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] != student_id:
                    rows.append(row)
                else:
                    found = True

        with open(self.filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)

        if found:
            print("Student deleted")
        else:
            print("Student not found")

    def update_student(self, student_id, name, age, grade):
        rows = []
        found = False

        with open(self.filename, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] == student_id:
                    rows.append([student_id, name, age, grade])
                    found = True
                else:
                    rows.append(row)

        with open(self.filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)

        if found:
            print("Student updated")
        else:
            print("Student not found")
