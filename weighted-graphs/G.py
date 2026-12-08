import sys

data = sys.stdin.read().split()
n = int(data[0])
pos = 1

d = []
for i in range(n):
    d.append([int(x) for x in data[pos:pos + n]])
    pos += n

for k in range(n):
    for i in range(n):
        for j in range(n):
            if d[i][k] + d[k][j] < d[i][j]:
                d[i][j] = d[i][k] + d[k][j]

neg = False
for i in range(n):
    if d[i][i] < 0:
        neg = True

if neg or n == 1:
    print(-1)
else:
    ans = None
    for i in range(n):
        for j in range(n):
            if i != j and (ans is None or d[i][j] < ans):
                ans = d[i][j]
    print(ans)