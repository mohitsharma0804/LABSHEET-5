t = ("python", "java", "c", "javascript")
longest = 0
for w in t:
    if len(w) > longest:
        longest = len(w)
print("Tuple:", t)
print("Longest word length:", longest)
