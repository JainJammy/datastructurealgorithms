#update list

myList=[1,2,3,4,5,6,7]

print(myList)

myList[2]=33

myList[4]=55

#time complexity of the list is O(1)

#space complexity of the list is O(1)
print(myList)

#insert method append method extend method

myList.insert(0,11)###time complexity o(n) space complexity O(N)

print(myList)


myList.append(55)###time complexixty o(N) space complexity o(N)

print(myList)

newList=[11,12,13,14] ##time complexixty O(N) space complexity o(N)

myList.extend(newList)

print(myList)