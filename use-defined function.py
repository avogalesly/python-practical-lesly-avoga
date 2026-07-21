#functions to add 2  numbers
def add(a,b):
    return a + b

   #function to find area of a rectangale
def arearectangle( lenght,width):
    return lenght * width

   #function to check in a number is prime
def isprime(n):
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n% i == 0:
            return False
    return True

    #function to compute fuctorials
def factorial(n):
    if n ==0:
        return 1
    results = 1
    for i in range (1,n+1):
        results *=i
    return results 


    #functions to display student details
def dislaystudent(name,admission,course):
    print(f"student:{name},admission:{admission},course:{course}")


    #demo calls
    print("add(10,5) =",add(10,5))
    print("arearectangle(4,5)=",arearectangle(4,5))
    print("isprime(7)=",isprime(7))
    print("isprime(10)=",isprime(10))
    print("factorial(5)=",factorial(5))
    "display_student"("lesly","A123","Computer science")

