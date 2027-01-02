from collections import deque
from collections import defaultdict

def bfs(V, E, R):
    result = []
    Q = deque()
    visited = [0]*(len(V)+1)
    visited[R] = 1
    Q.append(R)
    order=1
    while Q:
        u = Q.popleft()
        result.append(u)
        for v in E[u]:
            if visited[v]==0:
                order+=1
                visited[v] = order
                Q.append(v)
    return visited
    
import sys
input=sys.stdin.readline

n, m, R = map(int, input().split())
V = list(range(1, n+1))
E = [[] for _ in range(n+1)]
for _ in range(m):
    u,v=map(int, input().split())
    E[u].append(v)
    E[v].append(u)
for e in E:
    e.sort(reverse=True)
result=bfs(V, E, R)
print('\n'.join(map(str,result[1:])))