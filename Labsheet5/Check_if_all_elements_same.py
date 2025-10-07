t = (5, 5, 5, 5)
all_same = True
for x in t:
    if x != t[0]:
        all_same = False
        break
print("All elements same:", all_same)
