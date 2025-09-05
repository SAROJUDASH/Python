#Decorators =>Decorators are the special kind of function that takes another function as argument and returns the
#modified version of function without changing the original function
# We use @ to use decorator
# def mydecorator(func):
#     def abc():
#         print("Hello World")
#         func()
#         print("Hello World")
#     return abc

# @mydecorator
# def hello():
#     print("Hello, Saroj")
# hello()



class Student:
    @staticmethod
    def print_name():
        print("Saroj")

s1 = Student()
s1.print_name()