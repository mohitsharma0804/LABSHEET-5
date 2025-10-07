t = ((1, 2), (3, 4), (5, 6))
flat = ()
for sub in t:
    for val in sub:
        flat += (val,)
print("Nested:", t)
print("Flattened:", flat)
