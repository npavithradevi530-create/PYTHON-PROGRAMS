class Detail:
    def __init__(self):
        self.courses = [
            {"title": "python", "fee": 100, "instructor": "Imran"},
            {"title": "c-programming", "fee": 150, "instructor": "Meena"},
            {"title": "data structure", "fee": 200, "instructor": "Sarath"},
            {"title": "java", "fee": 250, "instructor": "Arjun"},
            {"title": "html", "fee": 50, "instructor": "Agalya"},
            {"title": "javascript", "fee": 100, "instructor": "Kathik"},
            {"title": "css", "fee": 75, "instructor": "Dass"},
            {"title": "kotlin", "fee": 120, "instructor": "Rajesh"},
            {"title": "c-sharp", "fee": 150, "instructor": "Prakash"},
            {"title": "python with oops", "fee": 180, "instructor": "Pradeep"},
            {"title": "react", "fee": 200, "instructor": "Ravi"}
        ]

    def print_courses_with_fees(self):
        print("Available courses with fees:")
        for course in self.courses:
            print(f"Course: {course['title']}, Fee: {course['fee']}, Instructor: {course['instructor']}")
        print()

class Student:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.enrolled_courses = []

    def enroll(self, course):
        self.enrolled_courses.append(course)
        print(f"Student '{self.name}' enrolled successfully in '{course.title}'")

    def show_enrolled_courses(self):
        print(f"Student '{self.name}' is enrolled in the following courses:")
        for course in self.enrolled_courses:
            print(f"- {course.title}")

class Instructor:
    def __init__(self, name):
        self.name = name

    def update_fee(self, course, new_fee):
        course["fee"] = new_fee
        print(f"Fee updated for '{course['title']}': ${course['fee']}")

    def show_taught_courses(self, courses):
        print(f"Instructor '{self.name}' is teaching the following courses:")
        for course in courses:
            print(f"- {course['title']}")

# Main program flow with menu
if __name__ == "__main__":
    # Initialize the learning platform details
    platform = Detail()

    # Initialize sample student and instructor
    student1 = Student("Nithiya", "nithiya@example.com")
    instructor1 = Instructor("Swathi")

    # Example of courses currently available (could be loaded from Detail class)
    courses = platform.courses

    # Menu-driven interface
    while True:
        print("==== Online Learning Platform ====")
        print("1. Enroll in a course")
        print("2. Show enrolled courses")
        print("3. Show courses taught by instructor")
        print("4. Update course fee (Admin/Instructor only)")
        print("5. Show all available courses")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            platform.print_courses_with_fees()
            course_to_enroll = input("Enter the course title to enroll: ")
            for course in courses:
                if course['title'].lower() == course_to_enroll.lower():
                    student1.enroll(course)
                    break
            else:
                print("Course not found.")

        elif choice == '2':
            student1.show_enrolled_courses()

        elif choice == '3':
            instructor1.show_taught_courses(courses)

        elif choice == '4':
            if isinstance(instructor1, Instructor):  # Check if user is an instructor (or admin)
                platform.print_courses_with_fees()
                course_to_update = input("Enter the course title to update fee: ")
                new_fee = float(input("Enter the new fee: "))
                for course in courses:
                    if course['title'].lower() == course_to_update.lower():
                        instructor1.update_fee(course, new_fee)
                        break
                else:
                    print("Course not found.")
            else:
                print("Permission denied. Only instructors can update fees.")

        elif choice == '5':
            platform.print_courses_with_fees()

        elif choice == '6':
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 6.")

