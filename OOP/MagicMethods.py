#Magic Method -> The special method that the python calls automatically under certain situation.
#Magic Method start and end with double underscore(__)

#__init__ :Is called automatically when an object is created
#__str__ :Is called automatically when an object is printed


class Student:
    name = "Saroj"
    def __str__(self):
        return "The str method is called"

    def __len__(self):
        return "The length method is called"  

s1 = Student()
print(s1)
print(len(s1.__len__()))
print(len(s1.__str__()))