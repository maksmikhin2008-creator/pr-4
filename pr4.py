class Person:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email


class Student(Person):
    def __init__(self, name, age, email, student_id):
        super().__init__(name, age, email)
        self.student_id = student_id
        self.courses = []
        self.grades = {}  # курс -> оценка
        self.gpa = 0.0

    def calculate_gpa(self):
        if not self.grades:
            self.gpa = 0.0
        else:
            self.gpa = sum(self.grades.values()) / len(self.grades)
        return self.gpa


class Professor(Person):
    def __init__(self, name, age, email, professor_id, department):
        super().__init__(name, age, email)
        self.professor_id = professor_id
        self.department = department
        self.courses_taught = []


class Course:
    def __init__(self, course_id, name, credits, professor):
        self.course_id = course_id
        self.name = name
        self.credits = credits
        self.professor = professor
        self.students = []

    def add_student(self, student):
        if student not in self.students:
            self.students.append(student)
            student.courses.append(self)

    def remove_student(self, student):
        if student in self.students:
            self.students.remove(student)
            student.courses.remove(self)


class University:
    def __init__(self, name):
        self.name = name
        self.students = []
        self.professors = []
        self.courses = []

    def add_student(self, student):
        self.students.append(student)

    def add_professor(self, professor):
        self.professors.append(professor)

    def add_course(self, course):
        self.courses.append(course)
        course.professor.courses_taught.append(course)

    def find_students_by_course(self, course):
        return course.students

    def find_courses_by_professor(self, professor):
        return professor.courses_taught