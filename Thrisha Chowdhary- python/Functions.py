# def function_name():
#     #Code block
#     print("Hello, world!")

# def greet():
#     print("Welcome to python Functions!")
# greet()


# #Passing Parameters and Arguments
# def greet_user(name):
#     print("Hello,", name)
# #Calling function with arguments
# greet_user("hero")


# #Positional Arguments
# def add(a,b):
#     print("Sum is:",a+b)
# add(5,10)

# #Keyword Arguments
# def introduce(name,age):
#     print(f"My name is {name} and I am {age} years old.")
# introduce(age=29, name="hero")

# #Default Arguments
# def greet(name="Guest"):
#     print("Hello,",name)
# greet()
# greet("ram")









# #Global variable
# x = 100
# def func():
#     #Local variable
#     y = 50
#     print("Inside function, x=",x)    #Access global
#     print("Inside function, y=",y)    #Access local
#     print("Outside function,x=",x)
#     print(y)





# #Higher order Functions
# #map()
# def square(x):
#     return x*x
# numbers = [1,2,3,4,5]
# squared = list(map(square,numbers))
# print(squared)

# #filter()
# def is_even(x):
#     return x%2 == 0
# numbers = [1,2,3,4,5,6]
# even_numbers = list(filter(is_even, numbers))
# print(even_numbers)

#reduce()
from functools import reduce
def add(x,y):
    return x+y
numbers = [1,2,3,4,5]
sum_numbers = reduce(add,numbers)
print(sum_numbers)



###QUESTIONS
# #1Q-Write a function mul_numbers(a,b) that returns the mul of a and b
# a = int(input("Enter the value a: "))
# b = int(input("Enter the value b: "))
# def mul(a,b):
#     print("Mul is=",a*b)
# mul(a,b)


# #2Q-The function should check if the number is even or odd and print:
# number = int(input("Enter the number:"))
# def check_even_odd(number):
#  if number % 2 == 0:
#     print(f"{number} is even.")
#  else:
#     print(f"{number} is odd.")
# check_even_odd(number)


# #3Q-The function should return the factorial of n
# num = int(input("Enter the num:"))
# def factorial(n):
#     a=1
#     for i in range(1,n+1):
#         a*=i
#     return a
# print(factorial(num))


# #4Q-Write a function largest_of_three(a,b,c)
# num1 = int(input("Enter first num:"))
# num2 = int(input("Enter second num:"))
# num3 = int(input("Enter third num:"))
# def largest_of(a,b,c):
#     if a>b and a>c:
#         return a
#     elif b>a and b>c:
#         return b
#     else:
#         return c
# print("Largest=", largest_of(num1,num2,num3))


# #5Q-Reverse_string
# str = input("Enter a string:")
# def reverse_string(s):
#     return s[::-1]
# print("Reversed String=",reverse_string(str))


# #6Q-The function should return the number of vowels(a,e,i,o,u) in the string passed
# s = input("Enter String:")
# def vowel(a):
#     vowel = ['a','e','i','o','u','A','E','I','O','U']
#     count = 0
#     for i in a:
#         if i in vowel:
#             count += 1
#     return count
# print(vowel(s))