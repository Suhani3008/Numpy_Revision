#Concatenation -> 
# axis0 -> vertical Stacking
# axis1 -> horizontal Stacking
# np.concatenate((arr1,arr2),axis=0)

import numpy as np

arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])

arr3 = np.array([[1,2],
                [3,4]])
arr4 = np.array([[5,6],
                [7,8]])

new_arr1 = np.concatenate((arr1,arr2),axis=0)
new_arr2 = np.concatenate((arr3,arr4),axis=1)
new_arr4 = np.concatenate((arr3,arr4),axis=0)

print(new_arr1)
print(new_arr2)
print(new_arr4)
