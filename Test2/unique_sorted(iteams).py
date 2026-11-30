unique_sorted = ([3, 1, 3, 2, 1])      
unique_sorted += (["b", "a", "b"])  
unique_sorted += ([])
new_list=([])

if (unique_sorted != new_list):
    if (unique_sorted > new_list):
            new_list += unique_sorted
    

print(new_list)