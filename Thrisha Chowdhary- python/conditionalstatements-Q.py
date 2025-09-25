## Explain about the conditional statements in python along with examples

# Conditional statements: it allows the program to execute the code based on whether the conditon is true or false

# #IF STATEMENT: it execute the code when only IF condition is true
# score = int(input("Enter the score: "))
# if score > 50:
#     print("The IF Statement")
#     print("Pass")

# #IF-ELSE STATEMENT: it is use when IF statement is false
# num = int(input("Enter the num: "))
# if num % 3 == 0:
#     print(f"The number {num} is divisible by 3")
# else:
#     print(f"The number {num} is not divisible by 3")

# #IF-ELIF-ELSE STATEMENT: it is used when more than two outcomes are there
# marks = int(input("Enter the marks: "))
# if marks > 90:
#     print("Grade = A")
# elif marks > 75:
#     print("Grade = B")
# elif marks > 60:
#     print("Grade = C")
# else:
#     print("Fail")



# # Q
# age = int(input("Enter the age: "))
# if age >= 18:
#     print("Eligible to Vote")
# else:
#     print("Not eligible to Vote")


# Q
num = int(input("Enter a number: "))         
count = 0
for i in range(1,num+1):
    if(num%i==0):        
        count+=1              
if (count==2):
    print("The given number is a prime number")
else:
    print("The given number is not a prime number")
