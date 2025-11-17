#Deletion ->
import numpy as np;
arr = np.array([10,20,30,40,50,60])
print(arr)

new_arr = np.delete(arr,2)
print(new_arr)


arr2D = np.array([[1,2,3],
                  [4,5,6]])
new2D = np.delete(arr2D,0,axis=0)
print(arr2D)
print(new2D)