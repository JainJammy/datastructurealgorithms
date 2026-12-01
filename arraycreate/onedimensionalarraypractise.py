from array import *
#1. Create an array and tranverse

my_array=array("i",[1,2,3,4,5])


for i in my_array:
    print(i)




#2. Access individul elements through indexes

print("Step 2")
print(my_array[3])



#3. Append any value to the array using append method
print("Step 3")
my_array.append(6)
print(my_array)

#4. Insert any value to the array using insert() method
print("Step 4")
my_array.insert(0,11)
print(my_array)




#5. Extend python array using extend method
print("Step 5")
my_array1=array('i',[21,22,25])
my_array1.extend(my_array1)
print(my_array1)

#6. add items from list to array using fromList() method
print("Step 6")
templist=[10,15,45]
my_array.fromlist(templist)
print(my_array)

#7. Remove any array element using remove() method
print("Step 7")
my_array.remove(11)
print(my_array)
#8. Remove last array element using pop method
print("Step 8")
my_array.pop()
print(my_array)
#9. fetch any element through using index method
#print("Step 9")
#print(my_array.index(21))
#10. reverse a python array using reverse method
print("Step 10")
my_array.reverse()
print(my_array)
#11. get array buffer information  through buffer_info() method
print("Step 11")
print(my_array.buffer_info())
#12. check for number of occurence of an element using count method
print("Step 12")
my_array.append(11)
print(my_array.count(11))
#13. convert array to string using toString() Method
print("Step 13")
strTemp=my_array.tostring()
print(strTemp)
ints=array("i")
ints.fromstring(strTemp)
print(ints)
#14. convert array to a python list with same elements using tolist() method
print("Step 14")
print(my_array.tolist())

#15. append a string to char using fromstring() method
#16. slice element from an array
print(my_array[1:4])