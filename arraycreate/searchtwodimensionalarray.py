import numpy as np
twoDArray=np.array([[11,12,13,4],[15,16,73,2],[12,23,45,56,78],[15,18,14,6]])
print(twoDArray)

def searchTDArray(array,value):
    for i in range(len(array)):
        for j in range(len(array[9])):
            if array[i][j]==value:
                return 'The value is located at index '+str(i)+""+str(j)
    return "The element not found"


