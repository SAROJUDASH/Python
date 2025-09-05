#Programming paradigms are the ways to organizing programs
#Python supports multiple paradigms.These are as follows
#a. Procedural oriented paradigm
#b. Functional oriented paradigm
#c. Object-oriented paradigm

#Object _>An object in OOP represents real-life objects.
#Every objects has two properties:
#for example emails
#1. Attributes: heading,subject, name, recipients list
#2. Behaviours:sending, adding attachments


#Object Oriented Programming(OOP) -> It is an approach of writing programs by
# creating classes and objects.

#class -> Class is a template/blueprint/prototype for creating objects.
# class is a collection of attributes and methods
# class is a collection of objects

#object -> Object is a instance created using the class.


#Constructor -> It is a special method used for initializing objects with attributes
#It is __init__() method
# First arguments is 'self'
#There are three types of constructor
#1. non parameterized constructor
# class Employee:
#     def __init__(self):
#         self.salary = 24000
#         self.age = 24        
# e1 = Employee()
# print(e1.__dict__)


#2. parameterized constructor
# class Employee:
#     def __init__(self,sal,ag):
#         self.salary = sal
#         self.age = ag
        
# e1 = Employee(24000,24)
# e2 = Employee(25000,10)

# print(e1.__dict__)
# print(e2.__dict__)


#Default constructor
# class Employee:
#     def __init__(self):
#         pass      
# e1 = Employee()
# print(e1.__dict__)

#without constructor:->object cannot be created



#isinstance() function
# class Demo:
#     pass
# d1 = Demo()
# class Employee:
#     def __init__(self,sal,ag):
#         self.salary = sal
#         self.age = ag
        
# e1 = Employee(24000,24)
# e2 = Employee(25000,10)

# print(e1.__dict__)
# # print(isinstance(obj,classname))
# print(isinstance(e1,Employee))


# if isinstance(obj,classname):
#     pass



#Instance methods
# setter method:- set values of instance variables
# getter method:- get values of instance variables
class Employee:
    def setName(self,nm):  #setter method
        self.name = nm

    def getName(self):   #getter method
        print("The name is:", self.name)
    
e1 = Employee()
e2 = Employee()
e1.setName(input("Enter the name:"))
e2.setName(input("Enter the name:"))
print(f"e1 object is:", e1.__dict__)
print(f"e1 object is:", e2.__dict__)

e1.getName()
e2.getName()