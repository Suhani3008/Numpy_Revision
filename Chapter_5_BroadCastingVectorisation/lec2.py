#Vectorisation->performing a operation in a array w/o using loops , faster than loops ,used in matrix operations

import numpy as np


list1 = [1,2,3]
list2 = [4,5,6]
result = [x+y for  x,y in zip(list1,list2)]
print(result)

#FastVec ->
arr1 = np.array([1,2,3,4,5,6])
arr2 = np.array([9,10,22,3,4,5])
res = arr1+arr2
print(res)