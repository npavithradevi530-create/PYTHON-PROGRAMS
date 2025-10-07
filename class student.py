class student:
    def __init__(self,name):
        self.name=name
        self.dob = "1.5.2003"
        self.bloodgr = "B"
        self.cgpa=5.6

    def  set_cgpa(self,cgpas):
        self.cgpa=cgpas
       

    def change_dob(self,dob):
        self.dob=dob

    def change_bloodgroup(self,blg):
        self.bloodgr=blg

    def display_deail(self):
        return self.name,self.cgpa ,self.bloodgr,float(self.cgpa)

ob1=student("nithiya")
ob1.set_cgpa(8.5)
ob1.change_dob("1.2.2006")
ob1.change_bloodgroup("o+")
print(ob1.display_detail())
ob2=student("nithiyashree")
ob2.set_cgpa(9.5)
ob2.change_dob("4.12.2006")
ob2.change_bloodgroup("a+")
print(ob2.display_detail())
ob3=student("harini")
ob3.set_cgpa(7.5)
ob3.change_dob("7.8.2006")
ob3.change_bloodgroup("b+")
print(ob3.display_detail())
        
        
         

        
