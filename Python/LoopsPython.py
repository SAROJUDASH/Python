#loops -> Loop is a technique to execute the same block of code repeatedly
#In python, we basically have two types of loops. For Loop and While Loop

#for loop()
#Syntax for For loop:
#for variable(iterator) in iterables:
   #code to be executed

# We use for loop when we already know the start point and end point
#Iterator -It is simply a variable that is used in loop to excess each element of the iterable
#Iterable -It is a group data type where group runs
#Iteration -It is a single time that a loop runs

#Example 1:
# list1 = [1,2,3,4,5]
# list2 = [1,"Saroj",3,"Udash",[1,2],{"age": 30},(1,"Shrestha")]
# for i in list2:
#     print(i)

#Example 2:Print the elements of the following list using a loop:
# list1 =[1, 4, 9, 16, 25, 36, 49, 64, 81,100]
# for i in list1:
#     print(i)


#Range()
#Syntax 
#range(start_value,end_value,step)
# range is exclusive so it does not take the end values

#Example 1:
# for i in range(5,10,2):
#     print(i)

# Example 2:
# dict1 = {
#     "name" : "Saroj",
#     "age" : 20,
#     "position" : "web developer"
# }
# for i in dict1:
#     print(i)
#result: Only seen key

#Example 3: Print numbers from 1 to 100.(using range)
# for i in range(1,101,1):
#     print(i)

#Example 4:Print numbers from 100 to 1.(using range)
# for i in range(100,0,-1):
#     print(i)


#Example 5:Print the multiplication table of a number n.(using range)
# num = int(input("Enter any integer:"))
# for i in range(1,11):
#     print(f"{num} * {i} = {num * i}")






#while Loop()
#Syntax for While Loop
#while(condition)
    #code to be executed
# We use while loop when we don't know the start point and end point
# While loop as a defeat,you may fail into the infinite loop trap in while loop
# don't do this type of element

#Example 1:
# a = 5
# b =10
# while a<b:
#     print("b is greater than a")


#Example 2:
# count = 1
# while count <= 5:
#     print("hello")
#     count += 1
# print("Loop ended")

#Example 4:Print numbers from 1 to 100.(using while loop)
# i = 1
# while i <= 100:
#     print(i)
#     i += 1

#Example 5:Print numbers from 100 to 1.(using while loop)
i =100
while i >= 1:
    print(i)
    i -= 1
print("Loop ended")

# numbers = [5,6,7,8,9]
# for i in numbers:
#     if i == 8:
#         break
#         print(i)
# print("outside the loop")


#Example 3:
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
#Example 1: Print numbers from 1 to 100 using for loop
