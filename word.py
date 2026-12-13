n = int(input())
for l in range(n):
    w = input()
    if len(w) > 10:
        print(w[0],len(w[1:-1]),w[-1], sep = "")
    else:
        print(w)
