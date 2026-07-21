#set operations,add,remove,and automatic dublicate removal

    #create set
numbers = {1,2,3,4,5}
print("initial set:",numbers)

  #add elements
numbers.add(6)
numbers.add(7)
print("after adding 6 and 7:",numbers)  #duplicates will be ignored

  #remove elements
numbers.remove(3)       #raises key errors if not present
numbers.discard (10)     #does nothing if not present
print("after removing 3 and discarding 10:",numbers)

    #dublicate and automatically remove
set= {1,2,2,3,3,3,4}
print("\nSet with duplicates:",set,"duplicates removed")


