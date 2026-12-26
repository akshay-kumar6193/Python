import numpy as np
# Mostly delas with rows and column
arr = np.array([1,2,3,4,5])
print(arr) # 1-D array

arr2 = arr.reshape(1,5) # 1-Row and 5-columns
print(arr2) # 2-D Array
print("============")
arr3 = np.array([[1,2,3,4,5],[1,2,3,4,5]])
print(arr3)
print("=============")

arr4 = np.arange(1,10,2)
print(arr4)

np.eye(3) # Identity matrix

# Vectorized operations

arr1 = np.array([1,2,3,4,5])
arr2 = np.array([6,7,8,9,10])

print("Addition : ",arr1+arr2)
print("Sub : ",arr1-arr2)
print("Mul : ",arr1*arr2)
print("div : ",arr1/arr2)
print("sqrt : ",np.sqrt(arr2))

# Array Slicing and indexing
arr = np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12]])

print(arr[1:]) 
# [[ 5  6  7  8]
#  [ 9 10 11 12]]
print(arr[1:,2:])
# [[ 7  8]
#  [11 12]]
print(arr[1:,1:3])
# [[ 6  7]
#  [10 11]]

# Modify elements
arr[0,0] = 100
print(arr)
arr[1:] = 200
print(arr)
# Logica operation

data = np.array([1,2,3,4,5,6,7,8])
print(data>5)
print(data[data>5])
# [False False False False False  True  True  True]
# [6 7 8]