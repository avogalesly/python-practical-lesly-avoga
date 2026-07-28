class animal:
    #class variable species
    species = "mammal"
    #class variable to count instances
    counter = 0

def int(self,name,sound):
    self.name = name
    self.sound = sound
    #private attribution for encapsulation
    self.age = 0
    animal.counter+= 1

def speak(self):
    print(f"{self.name} says {self.sound}")


    #getter for age
def get_age(self):
    return self.age

    #setter for age
def set_age(self,age):
    if age >= 0:
        self.age = age
    else:
        print("age cannot be negtaive")


    #speak method already defined
animal1 = animal("lion","roar") 
animal2 = animal("cat","meow")
animal1.speak()
animal2.speak()


    #class variable counter usage
print("number of animals created:",animal.counter)

 #inheritance:dog subclass
class Dog(animal):
    def speak(self):
        #override speak
        print(f"{self.name} barks:woof!")

dog = Dog("buddy","woof")
dog.speak()

#f.encapsulation:private_age acccessed via getter and setter
dog.set_age(5)
print("dog age:",dog.get_age())
dog.set_age(-1)  # invalid


   