import sys

data = sys.stdin.read().split()
n, s, t = int(data[0]), int(data[1]) - 1, int(data[2]) - 1
pos = 3

INF = float('inf')
d = []
for i in range(n):
    row = []
    for j in range(n):
        x = int(data[pos])
        pos += 1
        row.append(INF if x == -1 else x)   
    d.append(row)

for k in range(n):
    for i in range(n):
        for j in range(n):
            if d[i][k] + d[k][j] < d[i][j]:
                d[i][j] = d[i][k] + d[k][j]

if d[s][t] != INF:
    print(d[s][t])
else:
    print(-1)