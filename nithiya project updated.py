class Student:
    def __init__(self, name, email):
        self.st_name = name
        self.email_id = email
        self.courses_ = []
        self.progress = {}
        self.s_ins = {}

    def enrolling(self, course):
        course.enroll_student(self)
        self.progress[course.title] = 0  # initially it is 0
        self.s_ins[course.title] = course

    def course_status(self, course):
        if course.title in self.courses_:
            to_lesson = len(course.lessons)  # course class variable
            self.progress[course.title] += 1 / to_lesson * 100
            if self.progress[course.title] > 100:
                self.progress[course.title] = 100

    def show_st_details(self):
        print("Student name:", self.st_name)
        print("Enrolled courses and instructors:")
        for course, course_obj in self.s_ins.items():
            print(f"Course: {course}, Instructor: {course_obj.c_instructor}")
        print("Progress:", self.progress)

    def get_instructor(self, course_title):
        course = self.s_ins.get(course_title)
        return course.c_instructor if course else "Instructor not found"

    def update_progress(self, course_title):
        if course_title in self.courses_:
            course = self.s_ins.get(course_title)
            if course:
                to_lesson = len(course.lessons)
                self.progress[course_title] += 100 / to_lesson
                if self.progress[course_title] > 100:
                    self.progress[course_title] = 100
                print(f"Progress updated: {self.progress[course_title]}%")
            else:
                print(f"Course {course_title} not found.")
        else:
            print(f"Course {course_title} is not enrolled.")


class Detail:
    def __init__(self):
        self.course_s = ["python", "c-programming", "data structure", "java", "html", "javascript", "css", "kotlin", "c-sharp", "python with oops", "react"]
        self.instructors = ["SWATHI", "MEENA", "SARATH", "ARJUN", "AGALYA", "KATHIK", "DASS", "RAJESH", "PRAKASH", "PRADEEP", "RAVI", "DINESHKUMAR", "SATHISH"]
        self.lessons = {
            "python": ["basic", "datatypes", "looping", "string", "function", "files", "inheritance", "encapsulation", "abstraction"],
            "c-programming": ["basic", "data type", "loop", "conditional statement", "function", "recursion", "pointers", "structure", "files"]
        }

    def about(self):
        print("Available courses in our platform:", self.course_s)
        print("Staff:", self.instructors)

    def print_courses_and_lessons(self):
        print("Current courses and lessons:")
        for course, lessons in self.lessons.items():
            print(f"Course: {course}")
            for lesson in lessons:
                print(f"  - Lesson: {lesson}")
        print(f"Total courses: {len(self.course_s)}")
        print(f"Total lessons: {sum(len(lessons) for lessons in self.lessons.values())}")

    def print_instructors(self):
        print("Current instructors:")
        for instructor in self.instructors:
            print(f"  - {instructor}")
        print(f"Total instructors: {len(self.instructors)}")


class Lesson:
    def show_lesson(self, course):
        print(course.lessons)


class Courses:
    def __init__(self, title, faculty, detail_instance):
        self.title = title
        self.c_instructor = faculty
        self.stud = []
        self.detail_instance = detail_instance
        self.lessons = self.detail_instance.lessons.get(title, [])

    def add_lesson(self, n_lessons):
        self.lessons.append(n_lessons)
        self.detail_instance.lessons[self.title] = self.lessons  # Update lessons dictionary in Detail
        print("Lesson added successfully")
        self.detail_instance.print_courses_and_lessons()  # Print courses and lessons

    def enroll_student(self, student):
        self.stud.append(student.st_name)
        student.courses_.append(self.title)
        print("Course enrolled successfully")

    def add_course(self):
        print("Enter the course you want to add:")
        ac = input()
        self.detail_instance.course_s.append(ac)
        self.detail_instance.lessons[ac] = []  # Initialize an empty list for new course lessons
        print("Course added successfully")
        self.detail_instance.print_courses_and_lessons()  # Print courses and lessons

    def get_instructor(self):
        return self.c_instructor


class Instructor(Detail):
    def __init__(self, in_name):
        super().__init__()
        self.name_ins = in_name
        self.courses_i = []

    def add_instructors(self, new_ins):
        self.instructors.append(new_ins)
        self.courses_i.append(new_ins)
        print("Instructor added successfully")
        self.print_instructors()  # Print instructors

    def show_instructor_name(self):
        print("Instructor is:", self.name_ins)
        print("Courses instructed:", self.courses_i)


print("*" * 76 + " Welcome to the online learning platform " + "*" * 76)

a = Detail()
a.about()

print("Enter your name:")
na = input()
print("Enter your email:")
em = input()
s1 = Student(na, em)
i1 = Instructor("inm")
c1 = Courses("python", "Imran", a)
c2 = Courses("java", "Arjun", a)
c3 = Courses("kotlin", "prakash", a)
le1 = Lesson()


def case1():
    print("Enter the course you want to enroll in:")
    course_name = input()
    if course_name == "python":
        s1.enrolling(c1)
    elif course_name == "kotlin":
        s1.enrolling(c3)
    else:
        print("Course not available.")

    print("Yes or no: Do you want to know about student details?")
    ans = input().lower()
    if ans == "yes":
        s1.show_st_details()

    print("Yes or no: Do you want to know about course status?")
    cs = input().lower()
    if cs == "yes":
        print("Enter the course for which you want to know the status:")
        course_name = input()
        if course_name == "python":
            s1.course_status(c1)
        elif course_name == "java":
            s1.course_status(c2)
        else:
            print("Course not available.")


def case2():
    print("Instructor...")
    print("Yes or no: Do you want to add an instructor?")
    an = input().lower()
    if an == "yes":
        print("Enter the name of the instructor:")
        na_ins = input()
        i1.add_instructors(na_ins)
    print("Yes or no: Do you want to know details of the instructor?")
    ai = input().lower()
    if ai == "yes":
        i1.show_instructor_name()

def case3():
    print("Yes or no: Do you want to add lessons?")
    al = input().lower()
    if al == "yes":
        print("Enter the lesson you want to add:")
        lan = input()
        print("Enter the course you want to add lessons to:")
        con = input()
        if con == "python":
            c1.add_lesson(lan)
        elif con == "java":
            c2.add_lesson(lan)
        elif con == "kotlin":
            c3.add_lesson(lan)
        else:
            print("Course not available.")
    print("Yes or no: Do you want to add a course?")
    c_a = input().lower()
    if c_a == "yes":
        print("Which course object do you want to use to add the course (e.g., c1, c2, c3)?")
        course_obj = input()
        if course_obj == "c1":
            c1.add_course()
        elif course_obj == "c2":
            c2.add_course()
        elif course_obj == "c3":
            c3.add_course()
        else:
            print("Invalid course object.")


def case4():
    print("Enter the course for which you want to see the lessons:")
    course_name = input()
    if course_name == "python":
        le1.show_lesson(c1)
    elif course_name == "java":
        le1.show_lesson(c2)
    else:
        print("Course not available.")


def case5():
    print("Enter the course title to get the instructor:")
    course_title = input()
    instructor_name = s1.get_instructor(course_title)
    print(f"Instructor for {course_title}: {instructor_name}")


while True:
    print("1. Students to enroll\n2. Add instructor\n3. Manage courses\n4. Show lessons\n5. Get instructor of a course\n6. Update course progress")
    choice = int(input("Choice: "))

    if choice == 1:
        case1()
    elif choice == 2:
        case2()
    elif choice == 3:
        case3()
    elif choice == 4:
        case4()
    elif choice == 5:
        case5()
    elif choice == 6:
        print("Enter the course title to update progress:")
        course_title = input()
        s1.update_progress(course_title)
    else:
        print("Invalid choice")
        break

