my_list = [3,56,89,0,756,5]
if len(my_list) > 1:
    my_list = [my_list[-1]] + my_list[:-1]
print(my_list)