t = ("banana", "apple", "cherry", "date")
sorted_list = list(t)
for i in range(len(sorted_list)):
    for j in range(i+1, len(sorted_list)):
        if sorted_list[i] > sorted_list[j]:
            sorted_list[i], sorted_list[j] = sorted_list[j], sorted_list[i]
sorted_tuple = tuple(sorted_list)
print("Original:", t)
print("Sorted:", sorted_tuple)
