t1 = (1, 2, 3)
t2 = (4, 5, 6)
sum_tuple = ()
for i in range(min(len(t1), len(t2))):
    sum_tuple += (t1[i] + t2[i],)
print("Element-wise sum:", sum_tuple)
