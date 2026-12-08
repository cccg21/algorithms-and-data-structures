import sys

data = sys.stdin.read().split()
pos = 0

n = int(data[pos])
pos += 1

cost = [int(x) for x in data[pos:pos + n]]
pos += n

m = int(data[pos])
pos += 1

a = [[-1] * n for _ in range(n)]
for _ in range(m):
    x = int(data[pos]) - 1
    y = int(data[pos + 1]) - 1
    pos += 2
    a[x][y] = cost[x]
    a[y][x] = cost[y] 

s = 0
f = n - 1

INF = float('inf')
dist = [INF] * n
used = [False] * n
dist[s] = 0

for _ in range(n):
    v = -1
    for i in range(n):
        if not used[i] and (v == -1 or dist[i] < dist[v]):
            v = i
    if dist[v] == INF:
        break
    used[v] = True
    for u in range(n):
        if a[v][u] != -1 and dist[v] + a[v][u] < dist[u]:
            dist[u] = dist[v] + a[v][u]

if dist[f] != INF:
    print(dist[f])
else:
    print(-1)