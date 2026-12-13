p = int(input())
sure = 0
for t in range(p):
    q = list(map(int, input().split()))
    if q.count(1) > q.count(0):
        sure += 1
print(sure)
