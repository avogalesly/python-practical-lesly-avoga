#string operations:concentration,indexing,slicing

greeting = "hello"
name = "name"
 
 #concentration
fullgreeting = "greeting" + "name"
print("fullgreeting")

 #indexing
print["\nIndexing"]
print("first character of greeting:",greeting[0])
print("last character of greeting:",greeting[-1])

   #sling[start;end;step]
print("\nslicing")
print("greeting[1:4] :",greeting[1:4])  #"ell"
print("greeting[:3] :",greeting[:3])  #hel
print("greeting[2:] :",greeting[2:])  #
print("greetin[::-1]  :",greeting[::-1])#reverse

     #string method
text = "running is fun"  
print("\nOriginal text:",text)
print("strip[]  :",text.strip())              #remove whitespace
print("upper[]  :",text.upper())
print("lower[]  :",text.lower())
print("replace['fun','awesome'] :",text.replace("fun,""awesome"))
print("split[]   :",text.split)            #split on whitespace


