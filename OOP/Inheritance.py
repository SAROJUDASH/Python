# Inheritance => The child class inherits the attributes and methods of parent class
# class User:
#     def __init__(self,name,id, age, passCode):
#         self.name = name
#         self.id = id
#         self.age = age
#         self.passCode = passCode
#     def login(self):
#         print("Logged in")
#     def logout(self):
#         print("Logged out")
    
# class Student(User):
#     def login(self):
#         print("Student logged in")
    
# s1 = Student("Saroj",101,24,1122)
# print(s1.name)
# s1.login()
# s1.logout()




#Super() -> super() keyword is used to access methods of parent from our child class.
#    ->cannot be used override
#    ->can only access methods and not attribute


# class User:
#     def __init__(self,name,id, age, passCode):
#         self.name = name
#         self.id = id
#         self.age = age
#         self.passCode = passCode
#     def login(self):
#         print("Logged in")
#     def logout(self):
#         print("Logged out")
    
# class Student(User):
#     def __init__(self,marks,roll,name, id, age,passCode):
#         super().__init__(name,id,age,passCode)
#         self.marks = marks
#         self.roll = roll


#     def login(self):
#         print("OTP sent")
#         super().login()
    
# s1 = Student(90,123,"Saroj", 101,24,1122)
# print(s1.marks,s1.roll,s1.name,s1.id,s1.age,s1.passCode)
# # print(s1.name)
# s1.login()
# s1.logout()





#Types of inheritance 
# 1. Single-level Inheritance => The child class inherits from only single parent class
# 2. Multiple Inheritance => The child class inherits from multiple parent class
# 3. Multi-level Inheritance => The child class inherits from grandparent class and parent class

# class A:
#     def showa(self):
#         return "A"
#     def showb(self):
#         return "B"

# class B(A):
#     def showb(self):
#         return "B"
#     def showa(self):
#         return "A from class B"

# class C(B):
#     pass

# c1 = C()
# print(c1.showa())
# print(c1.showb())

# b1 = B()
# print(b1.showa())
# print(b1.showb())

# a1 = A()
# print(a1.showa())
# print(a1.showb())



#Single-Level Inheritance
# class Animal:
#     def sound(self):
#         print("Animals make sounds")

# class Dog(Animal):
#     def bark(self):
#         print("Dog bark")

# d = Dog()
# d.sound()
# d.bark()

#Multiple Inheritance
class A:
    def show1(self):
        print("A")

class B:
    def show2(self):
        print("B")

class C(A,B):
    def show3(self):
        print("C")

obj = C()
obj.show1()
obj.show2()
obj.show3()