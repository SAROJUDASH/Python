#task 1: Write a function to count integers, strings, and floats in a mixed list and return the result as a dictionary.
# def count_data_types(mixed_list):
#     try:
#         result = {
#             "int" : 0,
#             "str" : 0,
#             "float" : 0
#         }
#         for i in mixed_list:
#             if isinstance(i, int):
#                 result["int"] += 1
#             elif isinstance(i,str):
#                 result["str"] += 1
#             elif isinstance(i, float):
#                 result["float"] += 1

#         return result
            
    
#     except Exception as e:
#         print(e)
#     return None
# my_list = [1, 2 , "Saroj" ,4.4 , 9.99, "Price", 34, 3.23, "Nepal"]
# print(count_data_types(my_list))




#task 2: Use list comprehension to extract all prime numbers from a given list of numbers.
def extract_primes(numbers):
    try:
        primes = [n for n in numbers if isinstance(n, int) and n > 1 
                  and all(n % i != 0 for i in range(2, int(n**0.5) + 1))]
        return primes
    
    except Exception as e:
        print("Error:", e)
        return []


my_list = [2, 3, 4, 5, 6, 7, 8, 10, 11, 15, 17, 20, 22 , 23]
print("Prime numbers:", extract_primes(my_list))




#task 3:Define a class Rectangle with methods to calculate area and perimeter
# class Rectangle:
#     def area(self):
#         try:
#             l = int(input("Enter the length of the rectangle:"))
#             w = int(input("Enter the width of the rectangle:"))
#             print(f"Area of rectangle: {l * w}")
#         except Exception as e:
#             print(e)
    
#     def perimeter(self):
#         try:
#             l = int(input("Enter the length of the rectangle:"))
#             w = int(input("Enter the width of the rectangle:"))
#             print(f"Area of rectangle: {2*(l + w)}")
#         except Exception as e:
#             print(e)

# rec = Rectangle()
# rec.area()
# rec.perimeter()




#task 4: Create a class hierarchy (Person → Employee → Manager) and display all details from Manager. Use Inheritance
# class Person:
#     def input_person(self):
#         try:
#             self.name = input("Enter name: ")
#             self.age = int(input("Enter age: "))
#         except Exception as e:
#             print(e)
#             self.age = 0

# class Employee(Person):
#     def input_employee(self):
#         try:
#             self.id = input("Enter employee ID: ")
#             self.salary = float(input("Enter salary: "))
#         except Exception as e:
#             print(e)
#             self.salary = 0.0

# class Manager(Employee):
#     def input_manager(self):
#         try:
#             self.department = input("Enter department: ")
#         except Exception as e:
#             print(e)
#             self.department = "Unknown"

#     def display_details(self):
#         try:
#             print("Name:", getattr(self, 'name', 'Not set')) #getattr(object, attribute, default) ->Returns the value of attribute from object.
#             print("Age:", getattr(self, 'age', 'Not set'))
#             print("Employee ID:", getattr(self, 'id', 'Not set'))
#             print("Salary:", getattr(self, 'salary', 'Not set'))
#             print("Department:", getattr(self, 'department', 'Not set'))
#         except Exception as e:
#             print("Error in display_details:", e)



# mgr = Manager()
# mgr.input_person()
# mgr.input_employee()
# mgr.input_manager()
# mgr.display_details()
# print(mgr.display_details)




#task 5: Manually calculate the Method Resolution Order (MRO) for:
# class A:
#      pass
# class B(A):
#      pass
# class C(A):
#      pass
# class D(B, C):
#     pass

# Formula => class + merge(parent classes 1,parent class 2 ,..., [list of parent classes] )
# D = D + merge(B,C, B C)
# D = D + merge(B A, C A, B C)
# D = D B + merge(A, C A, C)
# D = D B C + merge(A, A)
#D B C A

# B = B + merge(A, A)
# B = B A

# C = C + merge(A, A)
# C = C A


#task 6: Write a Python program to read a text file and count how many times each unique word appears.
# Ignore case (e.g., Python and python should be treated as the same word).
# Ignore punctuation (. , ! ?).
# Output the result as a dictionary.

# import string  

# class WordCounter:
#     def set_file(self, filename):
#         self.filename = filename

#     def count_words(self):
#         file = open(self.filename, "r")
#         content = file.read()
#         file.close()

#         content = content.lower()

#         for p in string.punctuation:
#             content = content.replace(p, "")

#         words = content.split()

#         word_count = {}
#         for word in words:
#             if word in word_count:
#                 word_count[word] += 1
#             else:
#                 word_count[word] = 1

#         return word_count

# wc = WordCounter()
# wc.set_file("sample.txt") 
# result = wc.count_words()
# print(result)





#task 7: Write a program that:
# Reads two text files (file1.txt and file2.txt)
# Merges their content into a third file (merged.txt)
# Ensures that duplicate lines are not repeated.

# def merge_files(file1, file2, merged_file):
#     try:
        
#         file1= open(file1, 'r')
#         lines1 = file1.readlines()
#         file1.close()

    
#         file2 =open(file2, 'r')
#         lines2 = file2.readlines()
#         file2.close()
        
#         all_lines = lines1 + lines2
          
#         unique_lines = list(dict.fromkeys(line.strip() for line in all_lines))
        
#         merged_file = open(merged_file, 'w')
#         for line in unique_lines:
#          merged_file.write(line + '\n')
        
#         print(f"Files merged successfully into '{merged_file}' without duplicates.")
    
#     except FileNotFoundError as e:
#         print("File not found:", e)
#     except Exception as e:
#         print("An error occurred:", e)


# merge_files("file1.txt", "file2.txt", "merged.txt")





#task 8: Write a program to:
# Calculate the total marks obtained by each student.
# Store the results in a new file total_marks.txt in the format:
# Use class to store the marks, create a method to calculate total marks and store the marks with student name as dictionary
class Student:
    def set_data(self, name, marks):
        self.name = name
        self.marks = marks   

    def total(self):
        return sum(self.marks)


s1 = Student()
s1.set_data("saroj", [85, 90, 78])

s2 = Student()
s2.set_data("Sunil", [70, 65, 80])

s3 = Student()
s3.set_data("Sugam", [92, 88, 95])

results = {
    s1.name: s1.total(),
    s2.name: s2.total(),
    s3.name: s3.total()
}

file = open("total_marks.txt", "w")
for name, total in results.items():
    file.write(name + " : " + str(total) + "\n")
file.close()

print("Total marks saved")
