###slicing method
myList=['a','b','c','d','e','f']
myList[0:2]=['x','y']
print(myList[1:])

#pop method 

myList=['a','b','c','d','e','f']
#myList.pop(1)#index parameter or last will delete

#del myList[1] using index parameter
#del myList[2:4] using slicing delete method
myList.remove('e')

print(myList)