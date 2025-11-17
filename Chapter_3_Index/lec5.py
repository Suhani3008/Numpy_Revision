# .ravel() -> view - affect original Array
# .flatten() -> copy - Doesn't affect 

import numpy as np

arr_2D = np.array([[1,2,3],[4,5,6]])
print(arr_2D.ravel())
print(arr_2D.flatten())