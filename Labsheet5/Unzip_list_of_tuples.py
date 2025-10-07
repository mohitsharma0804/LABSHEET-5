lst = [(1, "a"), (2, "b"), (3, "c")]
nums, chars = (), ()
for n, c in lst:
    nums += (n,)
    chars += (c,)
print("Numbers:", nums)
print("Chars:", chars)
