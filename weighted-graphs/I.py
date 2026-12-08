import sys

data = sys.stdin.read().split()
n, m = int(data[0]), int(data[1])
pos = 2

INF = float('inf')
d = [[INF] * n for _ in range(n)]
for i in range(n):
    d[i][i] = 0

for _ in range(m):
    x = int(data[pos]) - 1
    y = int(data[pos + 1]) - 1
    w = int(data[pos + 2])
    pos += 3
    if w < d[x][y]:
        d[x][y] = w
        d[y][x] = w

for k in range(n):
    for i in range(n):
        for j in range(n):
            if d[i][k] + d[k][j] < d[i][j]:
                d[i][j] = d[i][k] + d[k][j]

best = -1
best_dist = INF
for i in range(n):
    far = max(d[i])
    if best == -1 or far < best_dist:
        best_dist = far
        best = i

print(best + 1)