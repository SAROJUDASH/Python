#Authentication system: Using file handling and function
#Register =>username,password =>append in file
#LOgin => read file content, check if credentials or not, if match login successfull else login failed
#JSON =>Javascript Object Notation because it is easier to convert dictionary to json and json to dictionary

# import json

# def login(username,password):
#     file = open("credentials.txt","r")
#     content = file.read()
#     file.close()

#     list_credentials = content.split("-")
#     for i in list_credentials:
#         if i != "":
#             dicti = json.loads(i)
#             if username in dicti and password == dicti[username]:
#                 print("Login successfull.")
#                 break

#     else:
#         print("Login failed.")



# def register(username,password):
#     file = open("credentials.txt","r")
#     content = file.read()
#     file.close()

#     list_credentials = content.split("-")
#     for i in list_credentials:
#         dicti = json.loads(i)
#         if username in dicti:
#             print("Username already exists. Choose another one.")
#             return

#     discredentials = {username : password}
#     jsoncredentials = json.dumps(discredentials)
#     file = open("credentials.txt", "a")
#     file.write(jsoncredentials+'-')
#     file.close()
#     print("Registration successfull.")


# while True:
#  choice = input("Enter l for login, r for register:").lower()

#  match choice:
#     case 'l':
#         username = input("Enter your username for login:")
#         password = input("Enter your password for login:")
#         login(username,password)
#     case 'r':
#         username = input("Enter your username for register:")
#         password = input("Enter your password for register:")
#         register(username,password)
#     case '_':
#         print("Invalid input")







import json

def login(username, password):
    file = open("credentials.txt", "r")
    content = file.read()
    file.close()

    list_credentials = content.split("-")
    for i in list_credentials:
        if i != "":   # skip empty strings
            dicti = json.loads(i)
            if username in dicti and password == dicti[username]:
                print("Login successful.")
                break
    else:
        print("Login failed.")


def register(username, password):
    file = open("credentials.txt", "r")
    content = file.read()
    file.close()

    list_credentials = content.split("-")
    for i in list_credentials:
        if i != "":   
            dicti = json.loads(i)
            if username in dicti:
                print("Username already exists. Choose another one.")
                return

    discredentials = {username: password}
    jsoncredentials = json.dumps(discredentials)
    file = open("credentials.txt", "a")
    file.write(jsoncredentials + "-")
    file.close()
    print("Registration successful.")


while True:
    choice = input("\nEnter (l) for login, (r) for register, (q) to quit: ").lower()

    match choice:
        case 'l':
            username = input("Enter your username for login: ")
            password = input("Enter your password for login: ")
            login(username, password)

        case 'r':
            username = input("Enter your username for register: ")
            password = input("Enter your password for register: ")
            register(username, password)

        case 'q':
            print("Exiting program. Goodbye!")
            break

        case _:
            print("Invalid input, please try again.")
