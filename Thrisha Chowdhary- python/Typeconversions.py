#1.List -> Tuple:
my_list = [1,2,3,4]
my_tuple = tuple(my_list)
print(my_tuple)
print(type(my_tuple))

#2.Tuple -> List
my_tuple = (5,6,7)
my_list = list(my_tuple)
print(my_list)
print(type(my_list))

#3.List -> Set (Remove Duplicates)
my_list = [1,2,2,3,3,4]
my_set = set(my_list)
print(my_set)
print(type(my_set))

#4.Set -> List
my_set = {10,20,30}
my_list = list(my_set)
print(my_list)

#5.Dictionary -> List of keys
student = {'name':'John','age':20,'grade':'A'}
keys_list = list(student.keys())
print(keys_list)

#6.Dictionary -> List of values
student = {'name':'John','age':20,'grade':'A'}
values_list = list(student.values())
print(values_list)

#7.Dictionary -> List of items (Tuples of key-value Pairs)
student = {'name':'John','age':20}
items_list = list(student.items())
print(items_list)
