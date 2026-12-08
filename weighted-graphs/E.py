import sys

data = sys.stdin.read().split()
pos = 0

n = int(data[pos]); pos += 1
d = int(data[pos]) - 1
v = int(data[pos + 1]) - 1
pos += 2
r = int(data[pos]); pos += 1

trips = [[] for _ in range(n)]
for _ in range(r):
    a = int(data[pos]) - 1
    t1 = int(data[pos + 1])
    b = int(data[pos + 2]) - 1
    t2 = int(data[pos + 3])
    pos += 4
    trips[a].append((t1, b, t2))

INF = float('inf')
dist = [INF] * n
used = [False] * n
dist[d] = 0

for _ in range(n):
    cur = -1
    for i in range(n):
        if not used[i] and (cur == -1 or dist[i] < dist[cur]):
            cur = i
    if dist[cur] == INF:
        break
    used[cur] = True
    for t1, b, t2 in trips[cur]:
        if dist[cur] <= t1 and t2 < dist[b]:
            dist[b] = t2

if dist[v] != INF:
    print(dist[v])
else:
    print(-1)