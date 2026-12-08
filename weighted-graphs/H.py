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
        if d[i][k]:                      
            for j in range(n):
                if d[k][j]:
                    d[i][j] = 1

for i in range(n):
    print(' '.join(map(str, d[i])))