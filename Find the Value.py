d = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}

print("Dictionary:", d)

key = int(input("Enter key to find value: "))

if key in d:
    value = d[key]
    print("Value =", value)
else:
    print("Key not found")