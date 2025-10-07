t1 = (1, 2, 3, 4)
t2 = (3, 4, 5, 6)
diff = ()
for x in t1:
    if x not in t2:
        diff += (x,)
print("Difference (t1 - t2):", diff)
