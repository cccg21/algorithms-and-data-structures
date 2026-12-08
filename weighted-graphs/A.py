import sys

data = sys.stdin.read().split()
n, s, f = int(data[0]), int(data[1]) - 1, int(data[2]) - 1
pos = 3

a = []
for _ in range(n):
    row = [int(x) for x in data[pos:pos+n]]
    a.append(row)
    pos += n

dist = [float('inf')] * n
used = [False] * n
dist[s] = 0

for _ in range(n):
    v = -1
    for i in range(n):
        if not used[i] and (v == -1 or dist[i] < dist[v]):
            v = i
    if dist[v] == float('inf'):
        break
    used[v] = True
    for u in range(n):
        if a[v][u] != -1 and dist[v] + a[v][u] < dist[u]:
            dist[u] = dist[v] + a[v][u]

if dist[f] != float('inf'):
    print(dist[f])
else:
    print(-1)
