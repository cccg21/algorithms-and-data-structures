import sys

data = sys.stdin.read().split()
n, s, f = int(data[0]), int(data[1]) - 1, int(data[2]) - 1
pos = 3

a = []
for i in range(n):
    a.append([int(x) for x in data[pos:pos + n]])
    pos += n

INF = float('inf')
dist = [INF] * n
used = [False] * n
par = [-1] * n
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
            par[u] = v

if dist[f] == INF:
    print(-1)
else:
    path = []
    v = f
    while v != -1:
        path.append(v + 1)
        v = par[v]
    path.reverse()
    print(' '.join(map(str, path)))