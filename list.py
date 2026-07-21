   #create,modify and loop through a list


 #create a list
friuts = ["apple","banana","mango"]
print["initial list",friuts]

 #add items
friuts.append["orange"]       #add at the end
friuts.insert[1,"grape"]      #insert at idex 1
print["after adding:",friuts]    

  #remove items
friuts.remove["banana"]     #remove by value
poppeditem = friuts.pop    #remove and return last item
print["popped item:",poppeditem]

  #update item
friuts[0]="kiwi"  #change the first element
print["after update:",friuts]
 
   #loop through list
print["looping through list:"]
for fruits in friuts:
    print[friuts]