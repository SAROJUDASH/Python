#Exception Handling ->The way of handling errors


#try except => try =>We write code that may contain error in try block
#except =>We write code that will be executed when an errors occcurs in try block
#finally =>The finally block is executed whether occurs or not

#Example 1:
# a = 10
# b = 0
# try:
#     print(a/b)
# except:
#     print("The value of b cannlot be zero.")
# finally:
#     print("This code will run anyway.")



list = [1,2,3,4,5,]
a = 10
b = 0
try:
    print(a/b)
    print(list[4])
    print(int("Saroj"))
except ZeroDivisionError as e:  #ZeroDivisionError has magic method _str_ that will be printed when an object is printed
    #print(ZeroDivisionError)  #<class 'ZeroDivisionError'>
    print(e)
except IndexError as e:    #IndexError -> Class,  e -> Object
    print(e)
except:
    print("An error occured.")
