my_list=[10,20,30,40,50,60,70,80,90]
target=50
if target in my_list:
    print(f"{target} in thw list")
else:
    print(f"{target} not in the list")

#Linear search

def linear_search(p_list,p_target):
    for i,value in enumerate(p_list):
        if value == p_target:
            return i
        return -1

linear_search(my_list,target)