   #class with constractor,instance var,class var and class method
class Student:
    school = "Pride Academy"     #class variable

    def int(self,name,admission,course):
        #instance variable
        self.name = name
        self.admission = admission
        self.course = course

    def display(self):
        print(f"{self.name},{self.admission},{self.course},school:(student.school)")

    #class method-(can modify class variable)
@classmethod
def changes_school(cls,new_school):
    cls.school = new_school
    print(f"school name chanded to:{cls.school}")

    #demostrate class method
print("initial school:",Student.school)
s1 = Student("sophia","S001","data science")
s2 = Student("james","J002","web development")


s1.display()
s2.display()
  
  #call class method to update school
Student.change_school("code institute")


  #all the instances see the new school name
s1.display()
s2.display()
