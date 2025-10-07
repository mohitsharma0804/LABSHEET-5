t = (1, 2, 2, 3, 4, 4, 5)
repeated = ()
for x in t:
    if t.count(x) > 1 and x not in repeated:
        repeated += (x,)
print("Repeated items:", repeated)
