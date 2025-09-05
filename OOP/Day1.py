#OOP in Python =>Object Oriented Programming
#To map with real world scenarios,we start using objects in code.
#This is called object oriented programming.


#class -> Class is a blueprint for creating objects.
  #creating class
 #class Student:
    # name = "Saroj Udash"

#object -> Object is a instance created using the class.
 #creating object(instance)
#  s1 = Student()
    #  print(s1.name)


#Implement all the programs till date with exception handling
#Explore about Inheritance, MRO order. if poissibe explore about other pillars of oop

#inheritance
#Inheritance allows a class to reuse code from another class.
#Derived a new class from an existing class so that new class inherits all members (attributes + methods) of existing class
#Single level inheritance => one parent and child class
#Multi-level inheritance => parent, child and grand-child class
#Hierarchical inheritance => one parent and multiple child class
#Multiple inheritance => class is derived from multiple base classes
#Hybrid inheritance =>
#Cyclic inheritance =>

class Animal:   # Parent Class
    def sound(self):
        print("Animal makes sound")

class Dog(Animal):   # Child class inherits Animal
    def sound(self):
        print("Dog barks")

class Cat(Animal):   # Child class inherits Animal
    def sound(self):
        print("Cat meows")

# Objects
a = Animal()
a.sound()

d = Dog()
d.sound()

c = Cat()
c.sound()





#MRO -> MEthod Resolution Object
#MRO repersents how properties (attributes + methods) are searched in inheritance.

#Rule 1: -> Python first search in child class and then goes to parent class
#        ->Priority is to child class

#Rule 2: ->MRO follows 'Depth First Left to Right Approach'
#                 O             mro(O)->Object
#                               mro(A) -> A,O   #A class search properties,then O class search properties
#            A    B    C        mro(B) -> B,O
#                               mro(C) -> C,O
#              X     Y          mro(X) -> X,A,B,C,O
#                               mro(Y) -> Y,B,C,O
#                 P             mro(P) -> P,X,Y,A,B,C,O   #throw attributr error


#Rule 3: -> you can use mro() method for knowing mro of any class objects
#Example:
class A:
    pass
class B:
    pass
class C:
    pass
class X(A,B,C):
    pass
class Y(B,C):
    pass
class P(X,Y):
    pass

print(X.mro())









# Calculate mro manually
#formula => class + merge(parent classes 1,parent classes 2,.............,[list of parent classes])

# class A:
#     def greet(self):
#         print("Hello from A")

# class B(A):
#     def greet(self):
#         print("Hello from B")

# class C(A):
#     def greet(self):
#         print("Hello from C")

# class D(B, C):
#     def greet(self):
#         print("Hello from D")

# class E(B, C):
#     def greet(self):
#         print("Hello from E")

# class F(D, E):
#     def greet(self):
#         print("Hello from F")

# print(F.mro())


#F + merge(D E )
#E + merge(C B)
#D + merge(B C)
#C + merge(A)
#B + merge(A)



#super() -> Super method calls the next class in the MRO order
