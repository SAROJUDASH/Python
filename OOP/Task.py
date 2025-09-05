#To create a reset password method that changes the encapsulated attribute 'password'

class Credentials:
    def __init__(self, username, password):
        self.username = username
        self.__password = password   

    def display(self):
        print("Username:", self.username)
        print("Password:", "*" * len(self.__password))  

    def reset_password(self, new_password, filename):
        try:
            self.__password = new_password

            f = open(filename, "w")
            f.write("Username: " + self.username + "\n")
            f.write("Password: " + self.__password + "\n")
            f.close()

            print("Password reset successfully and stored in file.")

        except Exception as e:
            print(e)



uname = input("Enter username: ")
pwd = input("Enter password: ")

cred = Credentials(uname, pwd)
cred.display()

new_pwd = input("Enter new password to reset: ")
cred.reset_password(new_pwd, "user_credentials.txt")
cred.display()
