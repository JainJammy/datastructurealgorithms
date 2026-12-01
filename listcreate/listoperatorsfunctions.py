#list operations / functions
a=[0,1]
a=a*4
print(a)


b=[1,2,3,4,5]
print(len(b))

c=[10,15,20,25]
print(max(c))


print(min(c))


print(sum(c))


print(sum(c)/len(c))


#total=0

#count=0
my_list=list()

while True:
    inp=input('Enter a number')
    if inp == 'done':break
    value=float(inp)
    my_list.append(value)
    average=sum(my_list)/len(my_list)
print("Average",average)