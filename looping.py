   #for and while loops

  #print numbers 1 to 20 using for
print("numbers 1 to 20")
for i in range(1,21):
    print(i,end="")
print("\n")

  #multiplication table of user-enterred number
num = int(input("enter a number of mulipliction table:"))
print(f"multipllication table of {num}:")
for i in range(1,11):
    print(f"{num}x{i}={num*i}")

    #sum of  numbers from 1 to 100 using while
total = 0
i = 1
while i <= 100:
    total += i
    i += 1
print("\nSum of 1 to 100={total}")


    #print even numbers betweeb 1 and 50
print("even numbers between 1 and 50")
for num in range(1,51):
    if num %2 == 0:
        print(num,end="")
print()
