## Even and Positive

# num = int(input("Enter the num: "))
# if num % 2 == 0 and num > 0:
#     print(f"The number {num} is even and positive")
# elif num % 2 == 0 or num > 0:
#     print(f"The number {num} is either even and positive")
# else:
#     print(f"The number {num} is neither even and positive")

                        #OR
# num = int(input("Enter the num: "))
# if (num % 2 == 0) and (num > 0):
#     print("True")
# else:
#     print("False")



## Simple Logic System

# Admin = str(input("Enter the name: "))
# Password = int(input("Enter the password: "))
# if Admin == "Thrisha" and Password == 1234:
#     print("access granted")
# else:
#     print("access denied")
                                 #OR

username = "admin"
password = "1234"

input_username = input("Enter username: ")
input_password = input("Enter password: ")

if (input_username == username) & (input_password == password):
    print("Access granted")
else:
    print("Access denied")