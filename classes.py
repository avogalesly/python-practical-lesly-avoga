   #student class and object creation
class student:
    def int(self,name,admission,course):
        self.name = name
        self.admission= admission
        self.course = course

    def display(self):
        print(f"name:{self.name},admission:{self.admission},course:self.course")
          

    #create three student objects
s1 = student("lesly","A001","computer science")
s2 = student("Edgar","B002","mathmatics")
s3 = student("charlie","C003","physics")

     #display their information
print("student details:")
s1.display()
s2.display()
s3.display()