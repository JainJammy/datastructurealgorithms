#amount of the memory and space required by the algorithm

#recursion approach
#space complexity of the code is O(n)
def sum(n):                                ##|______________________________
    if n <=0:                              ##|
        return 0                           ##|
    return n + sum(n-1)                    ##____________________________

sum(3)
sum(2)
sum(1)
sum(0)



#next example of recursion  approach

def pair_sum_sequence(n):
    total=0
    for i in range(n):
        total=total+pair_sum(i,i+1)
    return total

def pair_sum(a,b):
    return a+b
pair_sum_sequence(4)


