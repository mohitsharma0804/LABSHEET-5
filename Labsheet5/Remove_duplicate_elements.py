t = (1, 2, 2, 3, 4, 4, 5)
unique = ()
for x in t:
    if x not in unique:
        unique += (x,)
print("Original:", t)
print("Without duplicates:", unique)
