# try:
#     #Code that may cause error
# except<ExceptionType>:
#     #Code to handle error
# finally:
#     #Code that always error




##Eg-1
try:
    x = 10/0
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("Program ended")


##Eg-2 Multiple Exceptions
try:
    num = int("abc")
    result = 10/0
except ValueError:
    print("Invalid number")
except ZeroDivisionError:
    print("Cannot divide by Zero")
finally:
    print("Done")


##Eg-3 Catch any exception
try:
    f = open("data.txt")
except Exception as e:
    print("Error:",e)
finally:
    print("File handling attempted")