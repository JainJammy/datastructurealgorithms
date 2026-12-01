###inserting on two dimension array adding column and adding row

import numpy as np
twoDarray=np.array([[1,2,3,4],[3,5,6,7]])
print(twoDarray)
#axis=0 column axis=1 row
newTwoArray=np.insert(twoDarray,0,[[1,2,3,4]],axis=0)
print(newTwoArray)
newTwoArray=np.append(twoDarray,[[1,2,4,5]],axis=1)
print(newTwoArray)


##tranversing two dimension array
###searching an array

np_array=[[1,2,3,4,5],[6,7,8,9,10],[11,12,13,46]]

np_array.delete(np_array,0,)