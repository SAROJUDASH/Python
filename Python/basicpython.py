#print Hello World
# print("Hello World")

#user input
# name = str(input("Enter your name:"))
# print("my name is:", name)

#type casting
# num1 = int(input("Enter the first number:"))
# num2 = int(input("Enter the another number:"))
# print(num1 + num2)

# print(int("56"))
# print(float(12))
# print(str(56))
#print(int("Saroj Udash"))
# print(int(5.25))

#Data Type
# print(type(123))
# print(type("Sa Roj"))
# print(type(22.98))

# a = 10
# print(a)

#Mutable -int,float
#Non-Mutable -string,tuple

#Operators in python
#AND operator
# if 10>5 and 5<2:
#     print("True")
# else: 
#     print("False")

#OR operator
# if 10>5 or 5>2:
#     print("True")
# else: 
#     print("False")

#NOT operator
# if not 9<7:
#     print("True")
# else:
#     print("False")


#List 
# - It is a datatype in python that can store multiple values of different data types.
# -Even we can store another list inside a list, this process is called nested list
# -We use [] to define a list  

# a = [1,3,7,7,7.5,9.7,"Saroj", "Udash",[1,4,7,2]]
# print(a)
# print(type(a))

#append,clear,copy,count,extend,index,pop,push,remove,reverse,sort
#append() -Adds the elements at the end of the list
# a.append("Bachelor Completed")
# print(a)

#count() -Counts the no. of elements of the list
# print(a.count(7))

#index() -Returns the index of the element
# print(a.index(9.7))
#Get the fist element of the list
#Indexing always start from 0
# print(a[0])
# print(a[7])



#List Slicing - Create a new subset list from the original list
# b = a[0:6] # -The end value is always exclusive(The end value is not sliced)
#Start to ending slicing
# print(b)

#we also have same indexing and slicing inpython String
#Task: Implement all the indexing and slicing in string also
# name = "Saroj"
# print(name[0])

#strip() -Trim the string
# name = input("Enter your name:")
# print(name)
# print(name.strip)

#split()  -Returns the list of strings and we use seperator in split that is unique than other characters to separate sprit
# string  = "Playing,Singing, Dancing, Coding, Reading"
# print(string.split(","))

#Tuple => Tuple is a immutable data type in python that wraps the element in ()
# tuple = (1,2,3,4,5,4,3,2)
# x = tuple.count(3)
# print(x)
#Tuple is used to creates the constants
# a = tuple[3]
# print(a)
#How to convert used to tuple 
# list1 = [1,2,3,"Saroj", "Udash"]
# tup = tuple(list1)
# print(type(tup))

#Boolean DataType - This DataType is either true or false
# print(5>10)
# print(10<30)


#Set DataType -Set DataType is also a mutable datatype enclosed with {}.The index in set datatype is not fixed
# a = {1,2,"Saroj", 3,4, "Udash"}
# print(a)


#Todo: Explore the set methods in python
# a = {1,2,3,4,5}
# b = {3,4,5,6,7}
# print(a.union(b))
# print(a.intersection(b))
# print(a.difference(b))
# print(b.difference(a))


#Dictonary -It is a mutable data type where the data are store in key value pair.
#We use { } to define dictonary

# dictonary = {
#     "Saroj" : "Saaroj12",
#     "Udash" : "Udash123",
#     "Age" : 20
# }
# print(type(dictonary))
#We use to check the values if we already know the keys
#We use dict() to cast value in dictonary

# name = "Saroj"
# caste = "Udash"
# dict_credential = {name:caste}
# print(dict_credential)
# print(type(dict_credential))

# print(dict_credential.get(name))
# print(dict_credential.keys)


#Conditional statements -> The statement that are executed only if the condition is satisfied
#If Else, If Elseif....,loops,match

# If Else => The if block is executed only if the condition is true, if false ,else block is executed
# a = 10
# b = 20
# if a<b:
#     print("a is greater than b")
# else:
#     print("b is greater than a")


# age = int(input("Enter your age:"))
# if age > 18:
#     print("You are eligible for voting.")
# else:
#     print("You are not eligible for voting.")


#Elif ladder - We use elif keyword
# percentage = int(input("Enter your percentage:"))

# if percentage > 90:
#     print("A+")
# elif percentage >= 80 and percentage <=90:
#     print("A")
# elif percentage >= 70 and percentage <=80:
#     print("B+")
# elif percentage >= 60 and percentage <=70:
#     print("B") 
# elif percentage >= 50 and percentage <=60:
#     print("C+") 
# elif percentage >= 40 and percentage <=50:
#     print("C") 
# else:
#     print("Fail")

#Create a simple calculator system if esif
# num1 = int(input("Enter a number"))
# num2 = int(input("Enter a another number"))



#match -match checks if the user input matches with our case or not
#syntax   -match:
#     case matching_value
#      Executing code

# choice = input("Enter + for addition, - for subtraction, * for multiplication, / for division:")
# num1 = int(input("Enter a number:"))
# num2 = int(input("Enter another number:"))
# match choice:
#     case '+':
#         print("Addition is:",num1 + num2)
#     case '-':
#         print("Subtraction is:",num1 - num2)
#     case '*':
#         print("Multiplication is:",num1 * num2)
#     case '/':
#         print("Division is:",num1 / num2)
#     case '_':
#         print("Invalid Input")
    
# Names = ["Saroj","Roman","Sunil","Madan"]
# name = input("Enter your name:")
# if name not in Names:
#     print(f"{name}")

# credentials = {
#     "saroj" : "Sar123",
#     "sunil" : "Sunil987"
# }

# username = input("Enter your username:")
# password = input("Enter your password:")

# if username is credentials and credentials.get(username) == password:
#     print("Login successfully")
# else:
#     print("Login failed")




#loops -> Loop is a technique to execute the same block of code repeatedly
#In python, we basically have two types of loops. For Loop and While Loop

#Syntax for For loop:
#for variable(iterator) in iterables:
   #code to be executed
# We use for loop when we already know the start point and end point
#Iterator -It is simply a variable that is used in loop to excess each element of the iterable
#Iterable -It is a group data type where group runs
#Iteration -It is a single time that a loop runs
#list1 = [1,2,3,4,5]
# list2 = [1,"Saroj",3,"Udash",[1,2],{"age": 30},(1,"Shrestha")]
# for i in list2:
#     print(i)


#Range()
#Syntax 
#range(start_value,end_value,step)
# range is exclusive so it does not take the end values
# for i in range(5,10,2):
#     print(i)


# dict1 = {
#     "name" : "Saroj",
#     "age" : 20,
#     "position" : "web developer"
# }
# for i in dict1:
#     print(i)


#Syntax for While Loop
#while(condition)
    #code to be executed
# We use while loop when we don't know the start point and end point
# While loop as a defeat,you may fail into the infinite loop trap in while loop
# don't do this type of element
# a = 5
# b =10
# while a<b:
#     print("b is greater than a")

# numbers = [5,6,7,8,9]
# for i in numbers:
#     if i == 8:
#         break
#         print(i)
# print("outside the loop")



# while True:
#     choice = int(input("Enter 1 for addition, 2 for subtraction, 3 for exit:"))
#     num1 = int(input("Enter first number:"))
#     num2 = int(input("Enter first number:"))
#     match choice:
#         case 1:
#             print(num1 + num2)
#         case 2:
#             print(num1 - num2)
#         case 3:
#             print("Existing......")
#             break
#         case "_":
#             print("Invalid input")
        
#break and continue
#break -breaks and exists from the current loop
#continue - breaks the current iteration but continue the loops

#Task: Create a fully functional calculator system using loop
# while True:
#     choice = int(input("Enter 1 for addition, 2 for subtraction, 3 for multiplication, 4 for division, 5 for modulus, 6 for exit:"))
#     if choice == 6:
#         print("Exiting......")
#         break
#     num1 = int(input("Enter first number:"))
#     num2 = int(input("Enter first number:"))
#     match choice:
#         case 1:
#             print(num1 + num2)
#         case 2:
#             print(num1 - num2)
#         case 3:
#             print(num1 * num2)
#         case 4:
#             print(num1 / num2)
#         case 5:
#             print(num1 % num2)
#         case "_":
#             print("Invalid input")
# print("Thank you for using system")


 # update login register program using loop and function

 #till today we have done procedural programming
 #functions.py
 #We create a function and add the code that should be executed again 
 # and call the function whenever we need it

#We use "def" keyword to define a function
#Example of a simple function
#Syntax:
#def function_name():
      #block of code
#The function is not executed directly, we should call a function
# def my_function():
#     print("Saroj Udash")
#     print("Saroj Udash")
#     print("Saroj Udash")

#call the function => function_name()
# my_function()
#we use function to make our code reuseable

#task: write a function to division and multiplication

# choice = int(input("1 for division, 2 for multiplication:"))
# def div():
#     num1 = int(input("Enter first number:"))
#     num2 = int(input("Enter first number:"))
#     print(num1 / num2)

# def mul():
#     num1 = int(input("Enter first number:"))
#     num2 = int(input("Enter first number:"))
#     print(num1 *  num2)

# match choice:
#         case 1:
#             div()
#         case 2:
#             mul()
#         case "_":
#             print("Invalid input")

#arguments and parameters
# choice = int(input("1 for division, 2 for multiplication:"))
# num1 = int(input("Enter first number:"))
# num2 = int(input("Enter first number:"))
# def div(a,b):
#     print(a / b)

# def mul(a,b): #parameter
#     print(a*b)

# match choice:
#         case 1:
#             div(num1,num2) # arguments
#             #Positional arguments -The parameters takes the arguments according tonthe position(args)
#         case 2:
#             mul(a=num1,b=num2)
#             #Keyword arguments -key:value pairs (kwargs)
#         case "_":
#             print("Invalid input")


#Global variables 
#Local variables
#task update the calculator using function and using keyword positional arguments and use loop


#File Handling
