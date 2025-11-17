import numpy as np

#np.insert(array,index,value,axis=None)
# 2D - axis=0 row wise
#      axis=1 col wise
  
arr = np.array([1,2,3,4,5,6,9,11,12,13,14])
new_arr = np.insert(arr,7,10)

print(arr)
print(new_arr)

print("\nIN 2D - ARRAY ------>>>>>>")

arr2D = np.array([[1,2,3],
                  [4,5,6],
                  [10,11,12]])

new2DRow = np.insert(arr2D,1,[7,8,9],axis=0)
new2DCol = np.insert(arr2D,1,[7,8,9],axis=1)
new2DFlatten = np.insert(arr2D,1,[7,8,9],axis=None)
print(arr2D)
print(new2DRow)
print(new2DCol)
print(new2DFlatten)

