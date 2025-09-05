#Polymorphism -> The same object behaves differently according to the class(many forms)


class Bird: 
    @staticmethod  
    def sound():
        print("Bird Chirp")

class Dog():
    @staticmethod
    def sound():
        print("Dog barks")

class Cat(): 
    @staticmethod 
    def sound():
        print("Cat meows")


b1 = Bird()
b1.sound()

d1 = Dog()
d1.sound()

c1= Cat()
c1.sound()