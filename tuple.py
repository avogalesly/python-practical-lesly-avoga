#create a tuple,acess element,and show immutability

   #create a tuple
colors = ("red","green","blue","yellow")
print("Tuple:",colors)

   #access by idex
print("first color:",colors[0])
print("last color:",colors [-1])
print("slice[1.3]:",colors [1.3])
 
   #tuples are immutable - any attemp to change will raise an error
try:
     colors(0) = "purple"
except TypeError as e:
     print("\nError when tring to modify tuple")
     print("This proves tuple cannot be chamged after creation")

 


