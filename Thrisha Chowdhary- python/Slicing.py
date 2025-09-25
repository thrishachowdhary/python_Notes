fruits = ('apple','banana','mango','grapes','orange')

#Slice from index 1 to 3 (doesnot include index 3)
print(fruits[1:3])

#Slice from beginning upto index 3
print(fruits[:3])

#SLice from index 2 to end
print(fruits[2:])

#Step slicing: Every second element
print(fruits[::2])

#Reverse tuple
print(fruits[::-1])




#Count Method
numbers = (1,2,3,2,1,2)
count_2 = numbers.count(2)
print(count_2)


#Index Method
fruits = ('apple','banana','mango','apple')
index_apple = fruits.index('apple')
print(index_apple)