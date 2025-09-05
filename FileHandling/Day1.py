#File Handling -The process of handling files in python
#Python can be used to perform operations on a file(Read and write data)

#Types of all files
#Text Files: .txt, .docx, .log etc
#Binary Files: .mp4, .mov, .png, .jpeg etc

#Syntax:
  #f = open("file_name", "mode")  #file_name -> sample.txt, demo.docx   mode ->r:read mode,w:write mode a:append mode
  #data = f.read()
  #f.close

#File handling flow
#1. Open the file => We use open()
#2. Perform operation in file
#3. Close the file

# Read File =>  r =>read() ->If a file is opened in read method but file does not exist,it throws an error
#Write in File =>w =>write() ->If a file is opened in read method but file does not exist,it creates an empty file
#Append in File =>a =>write() ->If a file is opened in read method but file does not exist,it creates an empty file

# JSON ->Javascript Object Notation.It is similar to dictionary.
#Reading a file
#data = f.read()  -> reads entire file
#data = f.readline ->reads one line at a time
# file = open('abc.txt','r')
# content = file.read()
# print(content)
# print(type(content))
# file.close()

#Writing a file
#f = open("demo.txt", "w")
#f.write("This is a new line")  #Overwrites the entire files

#f = open("demo.txt", "a")
#f.write("This is a new line")  #adds to the file

# f = open("abc1.txt", "a")
# f.write("\nMy name is Saroj.")
# f.close()





# list =(content.split("."))
# for i in list:
#     print(i)

# file = open('abc.txt','a')
# content = file.write("Saroj Udash")
# file.close()

#Task: Write 10 hobbies in the file with the separator
#Ask user about their hobby
#print hobby found if hobby is in file else print hobby not found
hobbies = ["Reading", "Writing", "Gardening", "Cooking", "Dancing",
           "Singing", "Drawing", "Traveling", "Photography", "Sports"]

f = open ("hobbies.txt","w")
f.write()

user_hobby = input("Enter your hobby")
 
f = open("hobbies.txt","r")
data = f.read()

if user_hobby in hobbies:
    print("Hobby found:", user_hobby)
else:
    print("Hobby not found")

f.close()




# hobbies = ["Reading", "Writing", "Gardening", "Cooking", "Dancing",
#            "Singing", "Drawing", "Traveling", "Photography", "Sports"]

# with open("hobbies.txt", "w") as file:
#     file.write("|".join(hobbies))   

# user_hobby = input("Enter your hobby: ")

# with open("hobbies.txt", "r") as file:
#     content = file.read()
#     hobby_list = content.split("|")

# if user_hobby.strip().capitalize() in hobby_list:
#     print("Hobby found:", user_hobby)
# else:
#     print("Hobby not found")
