#built-in functions
my_list = [3,1,4,1,5]
print("lenght:",len(my_list))
print("max:",max(my_list))
print("sorted:",sorted(my_list))

 #user defined functions
def calculate_area(length,width):
    '''''returns area of rectangle,'''''
    return length * width
area = calculate_area(5,3)
print("area(5 * 3):",area)

  #fuctions with default parameter
def greet(name,greeting= "hello"):
    return f"{greeting},{name}!"
print(greet("Alice"))  #default
print(greet("Bob","hi"))  #override default


#functions with *args
def sum_all(*args):
    return sum(args)


print("sum of 1,2,3:",sum_all(1,2,3))
print("sum of 5,10,15,20:",sum_all(5,10,15,20))

  #lamba with map
square = lambda x:x**2
numbers = [1,2,3,4]
squared = list(map(square,numbers))
print("squared:",squared)


#variable scope
global_var = 10

def scope_demo():
    local_var = 5
    print("inside function-local_var:",local_var)
    global global_var
    global_var = 20 #modify global
    print("inside function-global_var modified:",global_var)

scope_demo()
print("outside function_global_var:",global_var)


