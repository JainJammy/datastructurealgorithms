#access tranversing a list

shopping_list=['Milk','Cheese','Butter']

for i in range(len(shopping_list)):
    shopping_list[i]=shopping_list[i]+"+"
    print(shopping_list[i])