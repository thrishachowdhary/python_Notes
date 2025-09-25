# #Create Integer Array
# import array               ##only write one time
# numbers = array.array('i',[1,2,3,4,5])
# print(numbers)

# #Create Float Array
# #import array
# float = array.array('f',[1.1,2.2,3.3])
# print(float)


# #Operations on Arrays
# #1.Accessing Elements(Indexing)
# #import array
# nums = array.array('i',[10,20,30,40])
# print(nums[0])
# print(nums[2])

# #2.Slicing Arrays
# #import array
# nums = array.array('i',[10,20,30,40,50])
# print(nums[1:4])
# print(nums[::-1])

# #3.Adding Elements
# #import array
# nums = array.array('i',[1,2,3])
# nums.append(4)
# print(nums)

# #Insert at specific index -> .insert(index,value)
# nums.insert(1,10)
# print(nums)

# #4.Removing Elements
# nums.remove(10)
# print(nums)

# #Remove element by index
# del nums[0]
# print(nums)

# #Basic Operation on Arrays
# print(len(numbers))
# print(sum(numbers))
# print(max(numbers))
# print(min(numbers))








##Indexing and slicing on arrays
#1Q-Create an array of integers and print the first element and the last element using indexing
import array               #OR (import arr)
int = array.array('i',[5,6,7,8,9])
print("First element:",int[0])
print("Last element:",int[-1])


#2Q-Print the elements from index 2 to 5 (inclusive of index 2, exclusive of index 5)
import array
nums = array.array('i',[1,2,3,4,5,6,7])
print(nums[2:5])


# #3Q-Slice with negative Indices
import array
arr = array.array('i',[10,20,30,40,50,60,70])
slice_arr = arr[-5:-2]
print("Slice array with negative indices:", slice_arr)

#4Q-Print every second element of the array starting from the beginning
import array
elements = array.array('i',[10,20,30,40,50,60,70])
print(elements[1::2])


#5Q-Given the array [5,10,15,20,25,30]: Slice the first 4 elements and calculate their sum
import array
arr = array.array('i',[5,10,15,20,25,30])
slice_arr = arr[:4]
# print("sum:",sum(numbers[:4])
total = 0
for num in slice_arr:
    total += num
print("Sliced array:", slice_arr)
print("sum:", total)


#6Q-Reverse array
import array
nums = array.array('i',[9,8,7,6,5,4])
reversed_arr = nums[::-1]
print("Reversed array:", reversed_arr)