## BREAK
# for num in range(1,100):
#     if num % 13 ==0:
#         print(f"Found it! The First number is divisible by 13 is {num}.")
#         break        #exit the loop immediately



# for number in range(1,10):
#     if number == 5:
#         print("Breaking the loop at number 5")
#         break
#     print("Number:", number)



# #Q-Find first even number
# numbers = [1,3,7,10,5,8]
# for num in numbers:
#     if num % 2 == 0:
#         print(f"First even number is {num}")   
#         break
#     print(num)    #it will print odd numbers which are present before the fisrt even number
# else:
#     print("There is no even number")
    

#Q-User input
# while True:
#  user_input = input("Enter 'exit' to stop: ")
#  if user_input == 'exit':
#     print("Exiting loop....")
#     break
#  print("You entered:", user_input)

    



## CONTINUE
# for i in range(1,11):
#     if i == 5:
#         continue           #skip this iteration
#     print(i)


# for number in range(1,6):
#     if number == 3:
#         print("Skipping number 3")
#         continue
#     print("Number:", number)


#Q-Skip negative number
# for number in range(-1,5):
#     if number < 0:
#         print("Skip negative number -1")
#         continue
#     print("Number:", number)
           #OR
# list1 = [1,-2,3,-4,5]
# for num in list1:
#     if num < 0:
#         continue
#     print(num)


# #Q-Skip multiples of 3
# for i in range(1,11):
#     if i % 3 == 0:
#         continue
#     print(i)
            




##PASS
# x = 10
# if x < 0:
#     pass          #TODO: Add handling for negative numbers
# else:
#     print("x is positive or zero")


# for number in range(1,4):
#     if number == 2:
#         pass          #Do nothing when number is 2
#     print("Number:", number)


#Q-Placeholder in if statement
for number in range(1,11):
    if number % 5 == 0:
        pass
    print("Number:", number)