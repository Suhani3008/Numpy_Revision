import numpy as np

arr = np.array([1,2,np.nan,4,np.nan,6])

cleaned_arr = np.nan_to_num(arr,nan=10)
clean = np.nan_to_num(arr) # default = 0
print(clean)
print(cleaned_arr)