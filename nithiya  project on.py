class student():
    def __init__(self,name,email):
        self.st_name=name
        self.email_id=email
        self.courses_=[]
        self.progress={}

    def enrolling(self,st_name,course):         # course->object of class course.
          courses.enroll_student(st_name,course)
          self.progress[course]=0       # initially it is 0
    def course_status(self):
          if course in self.courses_:
                to_lesson=len(course.lessons)# course class variable
                self.progress[course]=+1/(to_lesson)*100
                if self.progress[course]>100:
                      self.progress[course]=100

    def show_st_details(self):
          print("student name=",self.st_name)
          


class lesson():
      def __init__(self,title,content):
            self.title=title
            self.content=content

      def show_title(self):
            print(f"title name is {self.title}")


class courses(student):
    def __init__(self,title,faculty):
         self.title=title
         self.lessons=[]
         self.instructors=[]
         self.stud=[]
         self.courses_s=[]
    def add_lesson(self,lessons):
        self.lessons.append(lessons)
    def enroll_student(self,st_name,course):
        self.stud.append(st_name)
        
        student.courses_.append(self.title)
        
        print("courses enrolled successfully")
    def add_course(self,title):
        course_add=title            #courses _>class
        self.courses_s.append(course_add)


        
    def  __repr__(self):
        print(f"course title{self.title},instructor is mr/mrs{self.instructors},{self.lessons},{self.courses_s}")
        

class instructor():
      def __init__(self,in_name):
            self.name_ins=in_name
            self.courses_=[]
            self.instructors=[]
      def add_instructors(self,new_ins):
            self.instructors.append(new_ins)
            self.courses.append(self)

      
      def showinstructorname(self):
            print(f"instructor is {self.name_ins}")
            print(self.courses_)



st1=student("nithiya","menatchir77@gmal.com")
course=courses("python","imran")
ins=instructor("ravi")

#checking progress
st1.show_st_details()
courses.__repr__(course)
ins.showinstructorname()
course.add_course("c")
ins.showinstructorname()
course.add_lesson("functions")
course.__repr__()
ins.showinstructorname()
course.add_course("java")
course.__repr__()






        
