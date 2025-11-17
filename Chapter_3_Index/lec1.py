import numpy as np

arr = np.array([10,20,30,40])
print(arr[0])
print(arr[-1])

print("-----  SLICING  -----")

arr2 = np.array([1,2,3,4,5,6,7,8,12,3,5,64,421,12])

arr3 = arr2[0::2]
print(arr2)
print(arr3)