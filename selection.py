#if,if-else,if-elif-else,

   
    #determine pass fail based on score
score = 75
if score >= 50:
    print("score=",score,"pass")
else:
    print("score=",score,"fail")


     #to check even or odd
num = int(input("\nEnter a numbet to check even/odd"))
if num % 2  == 0:
    print(num,"is even")
else:
    print(num,"is odd")


     #find the largest of three numbers
a = 12
b = 45
c = 30
if a >= b and a >=c:
    largest = a
elif b >=a and b >=c:
    largest = b
else:
    largest = c
print("\nLargest of",a,b,c,"is",largest)

    


