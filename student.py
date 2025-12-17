class Student:
    def __init__(self, student_id, name, age, grade):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.grade = grade

    def to_list(self):
        return [self.student_id, self.name, self.age, self.grade]
