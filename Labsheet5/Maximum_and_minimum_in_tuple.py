t = (5, 12, 3, 9, 1)
max_val, min_val = t[0], t[0]
for num in t:
    if num > max_val: max_val = num
    if num < min_val: min_val = num
print("Tuple:", t)
print("Max:", max_val, "Min:", min_val)
