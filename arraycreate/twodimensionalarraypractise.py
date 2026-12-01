#day 1 11,15,10,6
#day 2 10,14,11,5
#day 3 12,17,12,5
#day 4 15,18,14,9
import numpy as np

twoDArray=np.array([[11,15,10,6],[10,14,11,5],[12,17,12,8],[15,18,14,9]])

print(twoDArray)

newTwoArray=np.insert(twoDArray,0,[[1,2,3,4]],axis=1)

print(newTwoArray)

newTwoArray=np.append(twoDArray,[[1,2,3,4]],axis=0)

print(newTwoArray)

def accessElements(array,rowIndex,colIndex):
    if rowIndex >=len(array) and colIndex >=len(array[0]):
        print('Incorrect Index')  
    else:
        print(array[rowIndex][colIndex])

accessElements(twoDArray,2,3)