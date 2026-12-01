###differents terms of input
##in this below case time complexity of the print item is O(N)
def print_items(a):
    for i in range(a):
        print(i)
    for j in range(a):
        print(j)

#below different case 
##time complexity On(a+b)
def print_items(a,b):
    for i in range(a):
        print(i)
    for j in range(b):
        print(j)

##incase of nested loop O(a*b)
def print_items(a,b):
    for i in range(a):
        for j in range(b):
            print(i,j)


#time complexity of the code is O(1)
def multiply_numbers(n):
    return n * n
print(multiply_numbers(100))
#Time complexity of the code is O(n)
"""print items of the code """
def print_items(n):
    for i in range(n):#O(n)
        print(i)      

"""Drop connstanst"""
#drop constant O(n)+O(n)=O(2n) dropping the constant O(N)
def print_items(n):
    for i in range(n):
        print(i)
    for j in range(n):
        print(j)

print_items(10)

"""calculating the items of print items using both range functions n+n=2n dropping the code O(n)"""

"""It is very possible that O(N) code is faster than O(1) for specific input"""

"""O(n^2)"""
def print_items(n):
    for i in range(n):
        for j in range(n):
            for k in range(n):
                print(i,j,k)

#n*n*n=n^3      


###Dropping the non dominant terms

#O(n^2+n) n^2 is higher than n hence n^2 will be picked up and n will be dropped down

def print_items(n):
    for i in range(n):
        for j in range(n):#####O(n^2)
            print(i,j)
    for k in range(n):####O(n)
        print(k)
###O(logn) time complexity

###linear search the arrray using O(n)

###divide and conquer technique using O(n^2)

###1 2 3 4 5 6 7 8 9
   #1 divide and conquere two parts 
   # 
   # 2^8=3
   # log2^8=3 

#log2^1,048,576=20





"""      O(n^2)
|       /  / O(n)
|      /  / 
|     /  /
|    /  /
|   /  /
|  /  /
| /  /
|/ /
|/________O(1)
"""