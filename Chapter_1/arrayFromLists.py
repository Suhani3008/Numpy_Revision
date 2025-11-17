import numpy as np

arr = np.array([1,2,3,4])
print(arr)

print("---- With default values ----")
zero_array = np.zeros((2,2))
print(zero_array)

print("---- With 1's values ----")
ones_array = np.ones((3,3))
print(ones_array)

print("---- With custom values ----")
filled_array = np.full((4,4),8)
print(filled_array)

