a = {10, 20, 30, 40}
b = {30, 40, 50, 60}

a.add(50)
b.remove(60)

print(a | b)
print(a & b)
print(a - b)
print(b - a)
print(len(a))