t = (5, 1, 9, 3, 7)
sorted_list = []
for num in t:
    sorted_list.append(num)

# Manual sort (Bubble sort style)
for i in range(len(sorted_list)):
    for j in range(i+1, len(sorted_list)):
        if sorted_list[i] > sorted_list[j]:
            sorted_list[i], sorted_list[j] = sorted_list[j], sorted_list[i]

sorted_tuple = tuple(sorted_list)
print("Original:", t)
print("Sorted:", sorted_tuple)
