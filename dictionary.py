#student dictionary with access and update

   #create a dictionatry
student = {"name":"lesly doe",
           "age":22,
           "course":"computer science"
           "grade""A"
}

print("original student info")
for key,value in student.items():
    print(f"{key}:{value}")



    #access values
print("\nname:",student["name"])
print("age:",student.get("age"))

   #update values
student["age"] = 22
student["grade"] = "A"
student["email"] = "leslydoe@gmail.com"

print("\nUpdate student info:")
for key,value in student.items():
    print(f"{key}:{value}")
