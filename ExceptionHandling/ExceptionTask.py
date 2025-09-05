#Implement all the programs till date with exception handling

def reverse_string():
    try:
        s = input("Enter a string: ")
        result = ""
        for i in s:
            result = i + result
        print("Reversed string is:", result)
    except Exception as e:
        print(e)



def even_number_list():
    try:
        even_numbers = [num for num in range(1, 101) if num % 2 == 0]
        print(f"Even number from 1 to 100 is: {even_numbers}")
    except Exception as e:
        print(e)



def tup():
    try:
        tuple_list = (89,4,7,30,9,70,5,8)
        user_input = int(input("Enter any number:"))
        if user_input in tuple_list:
            print(f"{user_input} is found in the tuple.")
        else:
            print(f"{user_input} is not found in the tuple.")
    except Exception as e:
        print(e)
    

def dic():
    try:
        credentials = {
            "saroj" : "Sar123",
            "sugam" : "Sug432",
            "roman" : "roo988",
            "sita" : "sita234"
        }
        username = input("Enter a username:")
        if username in credentials:
            print(f"{username} found in dictionary.")
        else:
            print(f"{username} not found in dictionary.")
    except Exception as e:
        print(e)
    
    
def conditional():
    try:
        num = int(input("Enter any number:"))
        if num == 0:
            print("It will be zero.")
        elif num % 2 == 0:
            print(f"{num} is even.")
        else:
            print(f"{num} is odd.")
    except Exception as e:
        print(e)   
    


        
def loop():
    try:
        for i in range(1,101):
            print(i)
    except Exception as e:
        print(e)    





def div():
    try:
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        result = num1 / num2   
        print("Result of division:", result)
    except ValueError:
        print("Please enter valid integers only.")
    except ZeroDivisionError:
        print("Division by zero is not allowed.")
    except Exception as e:
        print("Unexpected error:", e)


def mul():
    try:
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        print("Result of multiplication:", num1 * num2)
    except ValueError:
        print("Please enter valid integers only.")
    except Exception as e:
        print("Unexpected error:", e)




while True:
    print("1. Reverse a string")
    print("2. Even numbers list (1–100)")
    print("3. Search in tuple")
    print("4. Check username in dictionary")
    print("5. Check even/odd (conditional)")
    print("6. Print numbers 1 → 100 (loop)")
    print("7. Multiplication amd division (function)")
    print("8. Exit")

    try:
        choice = int(input("Enter your choice 1-8:"))
        if choice == 1:
            reverse_string()
        elif choice == 2:
            even_number_list()
        elif choice == 3:
            tup()
        elif choice == 4:
            dic()
        elif choice == 5:
            conditional()
        elif choice == 6:
            loop()
        elif choice == 7:
            try:
                choice = int(input("Enter 1 for division, 2 for multiplication: "))
                match choice:
                    case 1:
                        div()
                    case 2:
                        mul()
                    case _:
                        print("Invalid input, please choose 1 or 2.")
            except ValueError:
                print("Invalid choice, please enter a number.")
            except Exception as e:
                print("Unexpected error in main program:", e)
            
        elif choice == 8:
            print("Existing program...")
            break
        else:
            print("Invalid choice")
    except ValueError as e:
        print(e)
    except Exception as e:
        print(e)



    