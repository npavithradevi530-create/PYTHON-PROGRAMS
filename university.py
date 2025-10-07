class University:
    def __init__(self, name: str):
        self.name = name
        self.departments = []

    def add_department(self, department):
        self.departments.append(department)

    def __str__(self):
        return f"University: {self.name}"


class Department:
    def __init__(self, name: str):
        self.name = name
        self.courses = []

    def add_course(self, course):
        self.courses.append(course)

    def __str__(self):
        return f"Department: {self.name}"


class Course:
    def __init__(self, name: str, code: str):
        self.name = name
        self.code = code
        self.professor = None
        self.students = []

    def set_professor(self, professor):
        self.professor = professor

    def add_student(self, student):
        self.students.append(student)

    def __str__(self):
        return f"Course: {self.name} ({self.code})"


class Professor:
    def __init__(self, name: str):
        self.name = name
        self.courses = []

    def add_course(self, course):
        self.courses.append(course)

    def __str__(self):
        return f"Professor: {self.name}"


class Student:
    def __init__(self, name: str, student_id: str):
        self.name = name
        self.student_id = student_id
        self.courses = []

    def add_course(self, course):
        if len(self.courses) < 4:
            self.courses.append(course)
            return True
        else:
            print(f"Cannot enroll {self.name} in more than 4 courses.")
            return False

    def __str__(self):
        return f"Student: {self.name} ({self.student_id})"


class UniversityManagementSystem:

    def create_university(self):
        name = input("Enter university name: ")
        university = University(name)
        return university

    def create_department(self, university):
        name = input("Enter department name: ")
        department = Department(name)
        university.add_department(department)
        return department

    def create_course(self, department):
        name = input("Enter course name: ")
        code = input("Enter course code: ")
        course = Course(name, code)
        department.add_course(course)
        return course

    def create_professor(self):
        name = input("Enter professor name: ")
        professor = Professor(name)
        return professor

    def create_student(self):
        name = input("Enter student name: ")
        student_id = input("Enter student ID: ")
        student = Student(name, student_id)
        return student

    def register_course(self, student, course):
        if student.add_course(course):
            course.add_student(student)
        else:
            print(f"Enrollment failed for {course.name} for {student.name}.")

    def set_course_professor(self, course, professor):
        course.set_professor(professor)
        professor.add_course(course)

    def grade_student(self, course, student):
        grade = input(f"Enter grade for {student.name} in {course.name}: ")
        print(f"Grading {student.name} in {course.name}: {grade}")

    def view_student_records(self, student):
        print(f"Student Records: {student.name} ({student.student_id})")
        for course in student.courses:
            print(f"  {course.name} ({course.code})")


def main():
    ums = UniversityManagementSystem()
    
    # Create University
    university = ums.create_university()
    
    # Create Department
    department = ums.create_department(university)
    
    # Create up to 4 courses
    courses = []
    for _ in range(4):
        course = ums.create_course(department)
        courses.append(course)
    
    # Create Professors for each course
    professors = []
    for _ in range(4):
        professor = ums.create_professor()
        professors.append(professor)
    
    # Create Student
    student = ums.create_student()
    
    # Register student for each course
    for course in courses:
        ums.register_course(student, course)
    
    # Set professor for each course and grade the student
    for course, professor in zip(courses, professors):
        ums.set_course_professor(course, professor)
        ums.grade_student(course, student)
    
    # View student records
    ums.view_student_records(student)
    
    # Print all details at the end
    print("\n-- University Details --")
    print(university)
    
    print("\n-- Department Details --")
    print(department)
    
    print("\n-- Courses Details --")
    for course in courses:
        print(course)
    
    print("\n-- Professors Details --")
    for professor in professors:
        print(professor)
    
    print("\n-- Student Details --")
    print(student)

if __name__ == "__main__":
    main()
