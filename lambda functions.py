   #lambda functions with examples

   #labda to add two functions
add = lambda x,y:x+y
print("add(3,4)=",add(3,4))

 #lambda to multiply 2 numbers
multiply = lambda x,y:x*y
print("multiply(3,4)=",multiply(3,4))

  #use lambda with sorted()sort list tuples br second   element
pairs = [(1,"apples"),(3,"banana"),(2,"mango")]
sortedpairs = sorted("pairs,key=lambda pair:pair[1]")
print("sorted by fruit name:",sortedpairs)

   #filter()with lambda-get even number from a list
numbers = (1,2,3,4,5,6,7,8,9,10)
even_numbers = list(filter(lambda x:x%2 == 0,numbers)) 
print("even numbers:",even_numbers)

    #map()with lambda -square each number
squared = list(map(lambda x:x**2,numbers))
print("squared numbers:",squared)
