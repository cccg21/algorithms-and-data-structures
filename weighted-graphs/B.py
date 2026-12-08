import sys
import heapq

inp = sys.stdin.readline

num = int(inp())
INF = 2009000999
out = []

for _ in range(num):
    n, m = map(int, inp().split())

    a = [[] for _ in range(n)]
    for _ in range(m):
        x, y, w = map(int, inp().split())
        a[x].append((y, w))
        a[y].append((x, w))

    s = int(inp())

    dist = [INF] * n
    dist[s] = 0
    heap = [(0, s)]
    pop = heapq.heappop
    push = heapq.heappush

    while heap:
        d, v = pop(heap)
        if d > dist[v]:
            continue
        for u, w in a[v]:
            nd = d + w
            if nd < dist[u]:
                dist[u] = nd
                push(heap, (nd, u))

    print(' '.join(map(str, dist)))