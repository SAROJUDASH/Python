#Abstraction -> Hiding the complexity from the user and only showing that is needed.
# class Bike:
#     status = False
#     petrol = False
#     brake = False

#     def start(self):
#         self.status = True
#         self.petrol = True
#         self.brake = True
#         print("Bike engine started....")
# b1 = Bike()
# b1.start()


#abstractmethod
#ABC -Abstract Base Class
from abc import ABC, abstractmethod

class Teacher(ABC):
    @abstractmethod
    def teaches(self):
        print("I am a teacher.")

class EnglishTeacher(Teacher):
    def teaches(self):
        print("I am a English teacher.")

class MathTeacher():
    def teaches1(self):
        print("I am a Math teacher.")


m1 = EnglishTeacher()
m1.teaches()