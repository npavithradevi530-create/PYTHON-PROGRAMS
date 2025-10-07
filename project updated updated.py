class Detail:
    def __init__(self):
        self.course_s = ["python", "c-programming", "data structure", "java", "html", "javascript", "css", "kotlin", "c-sharp", "python with oops", "react"]
        self.instructors = ["Imran", "Meena", "Sarath", "Arjun", "Agalya", "Kathik", "Dass", "Rajesh", "Prakash", "Pradeep", "Ravi", "Dineshkumar", "Sathish"]
        self.lessons = {
            "python": ["basic", "datatypes", "looping", "string", "function", "files", "inheritance", "encapsulation", "abstraction"],
            "c-programming": ["basic", "data type", "loop", "conditional statement", "function", "recursion", "pointers", "structure", "files"]
        }
        self.course_fees = {
            "python": 100,
            "c-programming": 150,
            "data structure": 200,
            "java": 250,
            "html": 50,
            "javascript": 100,
            "css": 75,
            "kotlin": 120,
            "c-sharp": 150,
            "python with oops": 180,
            "react": 200
        }
        self.course_instructors = {
            "python": "Imran",
            "c-programming": "Meena",
            "data structure": "Sarath",
            "java": "Arjun",
            "html": "Agalya",
            "javascript": "Kathik",
            "css": "Dass",
            "kotlin": "Rajesh",
            "c-sharp": "Prakash",
            "python with oops": "Pradeep",
            "react": "Ravi"
        }

    def about(self):
        print("Available courses in our platform:")
        for course in self.course_s:
            fee = self.course_fees.get(course, "N/A")
            instructor = self.course_instructors.get(course, "Unknown")
            print(f"Course: {course}, Fee: {fee}, Instructor: {instructor}")
        print("Staff:", self.instructors)

    def add_course(self, course_title, fee, instructor):
        if course_title in self.course_s:
            print(f"Course {course_title} already exists.")
        else:
            self.course_s.append(course_title)
            self.course_fees[course_title] = fee
            self.course_instructors[course_title] = instructor
            self.lessons[course_title] = []
            print(f"Course {course_title} added successfully.")

    def add_lesson(self, course_title, lesson_title):
        if course_title in self.course_s:
            self.lessons[course_title].append(lesson_title)
            print(f"Lesson {lesson_title} added to course {course_title}.")
        else:
            print(f"Course {course_title} does not exist.")

    def add_instructor(self, instructor_name):
        if instructor_name in self.instructors:
            print(f"Instructor {instructor_name} already exists.")
        else:
            self.instructors.append(instructor_name)
            print(f"Instructor {instructor_name} added successfully.")


class Student:
    def __init__(self, name, email):
        self.st_name = name
        self.email_id = email
        self.courses_ = []
        self.progress = {}
        self.s_ins = {}

    def enrolling(self, course, detail_instance):
        if course.title in detail_instance.course_s:
            course.enroll_student(self)
            self.progress[course.title] = 0  # initially it is 0
            self.s_ins[course.title] = course
            print(f"Student {self.st_name} enrolled successfully in {course.title}")
        else:
            print(f"Course {course.title} does not exist.")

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


class Courses:
    def __init__(self, title, faculty, detail_instance):
        self.title = title
        self.c_instructor = faculty
        self.stud = []
        self.detail_instance = detail_instance
        self.lessons = self.detail_instance.lessons.get(title, [])

    def enroll_student(self, student):
        self.stud.append(student.st_name)
        student.courses_.append(self.title)
        print("Course enrolled successfully")


class Admin(Detail):
    def __init__(self):
        super().__init__()


# Initialize admin and student
admin = Admin()
print("*" * 76 + " Welcome to the online learning platform " + "*" * 76)
admin.about()

print("Enter your name:")
na = input()
print("Enter your email:")
em = input()
s1 = Student(na, em)

while True:
    print("\nAdmin Menu")
    print("1. Add course\n2. Add lesson\n3. Add instructor\n4. Exit admin menu")
    admin_choice = int(input("Choice: "))

    if admin_choice == 1:
        print("Enter the course title to add:")
        course_title = input()
        print("Enter the fees for the course:")
        fee = float(input())
        print("Enter the instructor for the course:")
        instructor = input()
        admin.add_course(course_title, fee, instructor)

    elif admin_choice == 2:
        print("Enter the course title to add a lesson to:")
        course_title = input()
        print("Enter the lesson title to add:")
        lesson_title = input()
        admin.add_lesson(course_title, lesson_title)

    elif admin_choice == 3:
        print("Enter the name of the instructor to add:")
        instructor_name = input()
        admin.add_instructor(instructor_name)

    elif admin_choice == 4:
        print("Exiting admin menu...")
        break

    else:
        print("Invalid choice. Please choose again.")

while True:
    print("\nStudent Menu")
    print("1. Enroll in a course\n2. Show instructor\n3. Show course progress\n4. Get instructor of a course\n5. Update course progress\n6. Show all courses with fees\n7. Exit")
    choice = int(input("Choice: "))

    if choice == 1:
        print("Enter the course you want to enroll in:")
        course_name = input()
        if course_name in admin.course_s:
            course = Courses(course_name, admin.course_instructors[course_name], admin)
            s1.enrolling(course, admin)
        else:
            print("Course not available.")

    elif choice == 2:
        print("Student details:")
        s1.show_st_details()

    elif choice == 3:
        print("Enter the course for which you want to know the status:")
        course_name = input()
        if course_name in admin.course_s:
            course = Courses(course_name, admin.course_instructors[course_name], admin)
            s1.course_status(course)
            print(f"Progress for {course_name}: {s1.progress[course_name]}%")
        else:
            print("Course not available.")

    elif choice == 4:
        print("Enter the course title to get the instructor:")
        course_title = input()
        instructor_name = s1.get_instructor(course_title)
        print(f"Instructor for {course_title}: {instructor_name}")

    elif choice == 5:
        print("Enter the course title to update progress:")
        course_title = input()
        s1.update_progress(course_title)

    elif choice == 6:
        admin.about()

    elif choice == 7:
        print("Exiting...")
        break

    else:
        print("Invalid choice. Please choose again.")
