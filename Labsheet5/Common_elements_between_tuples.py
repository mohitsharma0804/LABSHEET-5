t1 = (1, 2, 3, 4)
t2 = (3, 4, 5, 6)
common = ()
for x in t1:
    if x in t2 and x not in common:
        common += (x,)
print("Common elements:", common)
