#Conditional statements -> The statement that are executed only if the condition is satisfied
#If Else, If Elif....,loops,match

# If Else => The if block is executed only if the condition is true, if false ,else block is executed
#Example 1:
# a = 10
# b = 20
# if a<b:
#     print("a is greater than b")
# else:
#     print("b is greater than a")


#Example 2:
# age = int(input("Enter your age:"))
# if age > 18:
#     print("You are eligible for voting.")
# else:
#     print("You are not eligible for voting.")


#Elif ladder - We use elif keyword
# if-elif-else(Syntax)
#  if(condition):
#         Satement1
# elif(condition):
#         Statement2
# else:
#         StatementN

#Example 3:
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


#Create a simple calculator system if-elif-else
# num_1 = float(input("Enter first number:"))
# num_2 = float(input("Enter second number:"))
# oper = input("Enter operation (+, -, *, /,%): ")
# if oper == "+":
#     print("Result", num_1 + num_2)
# elif oper =="-":
#     print("Result", num_1 - num_2)
# elif oper =="*":
#     print("Result", num_1 * num_2)
# elif oper =="/":
#     print("Result", num_1 / num_2)
# elif oper =="%":
#     print("Result", num_1 % num_2)
# else:
#     print("Invalid operation")

# #Example 4:
# light = "green"
# if light == "green":
#     print("go")
# elif light == "red":
#     print("stop")
# elif light == "yellow":
#     print("look")
# else:
#     print("light is broken.")

#WAP to check if the number entered by the user is odd or even.
# num = int(input("Enter a number:"))
# if num % 2 == 0:
#     print(f"{num} is even.")
# else:
#     print(f"{num} is odd.")

#WAP to check if a number is a multiple of 7 or not.
# num = int(input("Entera number:"))
# if num % 7 == 0:
#     print(f"{num} is multiple of 7")
# else:
#     print(f"{num} is not multiple of 7")


#match -match checks if the user input matches with our case or not
#syntax   -match:
#     case matching_value
#      Executing code

#Example 5:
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

#Example 6:
# Names = ["Saroj","Roman","Sunil","Madan"]
# name = input("Enter your name:")
# if name in Names:
#     print(f"{name} is present in the list.")
# else:
#     Names.append(name)
#     print(Names)
    # print(f"{name} is not present in the list.")
#f strings helps to print the variables inside the string.
#f stand for format

# Names = ["Saroj","Roman","Sunil","Madan"]
# name = input("Enter your name:")
# if name not in Names:
#     print(f"{name} is present in the list.")
# else:
#     # Names.append(name)
#     # print(Names)
#     print(f"{name} is not present in the list.")




# credentials = {
#     "saroj" : "Sar123",
#     "sunil" : "Sunil987"
# }

# username = input("Enter your username:")
# password = input("Enter your password:")

# if username in credentials and credentials.get(username) == password:   #credentials[username] == password:
#     print("Login successfully.")
# else:
#     print("Login failed.")