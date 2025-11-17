# Check DATATYPE ---->>>>

import numpy as np

arr = np.array([12,30,12,90])
print(arr.dtype)

arr1 = np.array([12,30,12.5,90])
print(arr1.dtype)


# CHANGE DATATYPE ----->>>>>

arr3 = np.array([1.1,2.2,6.8,8.2,90])
int_arr = arr3.astype(int)

print(f"ARRAY -> {arr3} \nType -> {arr.dtype} ")
print(f"Updated_ARRAY -> {int_arr} \nType -> {int_arr.dtype} ")
