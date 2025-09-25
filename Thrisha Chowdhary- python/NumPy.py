# #Creating a NumPy Array
# import numpy as np
# #1D array
# arr1 = np.array([1,2,3,4,5])
# print(arr1)

# #2D array(matrix)
# arr2 = np.array([[1,2,3],[4,5,6]])
# print(arr2)



# #Eg:- Adding 2 arrays
# #Using python arrays(with looping):
# import array
# a = array.array('i',[1,2,3])
# b = array.array('i',[4,5,6])
# result = array.array('i', [a[i] + b[i] for i in range (len(a))])
# print(result)

# #Using NumPy array(vectorized):
# import numpy as np
# a = np.array([1,2,3])
# b = np.array([4,5,6])
# result = a+b
# print(result)




#A. Basic Array Information
import numpy as np
arr = np.array([1,2,3,4,5,6])
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)


# #B. Creating arrays with NumPy
# import numpy as np
# print(np.zeros(5))
# print(np.ones(5))
# print(np.arange(1,10,2))


#C. Indexing and slicing
import numpy as np
arr = np.array([10,20,30,40,50])
print(arr[0])
print(arr[-1])
print(arr[1:4])