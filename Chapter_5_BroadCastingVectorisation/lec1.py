#BroadCasting -> It expandss smaller array to larger array for matching , faster than loops 
import numpy as np

prices = np.array([10,20,30,40])
discount = 10
final_prices = prices - (prices*discount/100)
print(final_prices)

#RULE 1 -> Matching Dimension
#Rule 2 -> Expanding Single Elements
#Rule 3 -> Incompatible Shape

# 1d -> 2d
