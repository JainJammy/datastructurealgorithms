from array import *
arr1=array('i',[1,2,3,4,5,5])
arr2=array('d',[1.3,1.2,1.5])


arr1.insert(2,9)
print(arr1)

def traverseanArray(array):
    for i in array:#Time complexity O(N)
        print(i)    #Time complexity O(1)

traverseanArray(arr1)