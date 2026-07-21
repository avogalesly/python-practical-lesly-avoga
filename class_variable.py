   #class variable shared by all instances
class School:
    school_name = "Lanana High School"  #share dy all students

    def int(self,name,admission,course):
        self.name = name
        self.admission = admission
        self.course = course

    def display(self):
        print(f"{self.name},{self.admission},{self.course},school:{School.school_name}")
         

    #create objects
s1 = School("liam","E101","science")
s2 = School("Nice","L102","Arts")
  
    #acess class variable via class and instances
print("school.school_name=",School.school_name)
print("s1.school_name=",s1.school_name)
print("s2.school_name=",s2.school_name)
 
    #display student info
s1.display()
s2.display()

    #changing variable affects all instances
School.school_name = "new High School"
print("\nAfter changing school name")
s1.display()
s2.display()