t = ('red', 'green', 'blue', 'yellow')
x = input("Enter element: ")
if x in t:
    print(x, "found at index", t.index(x))
else:
    print(x, "not found")
