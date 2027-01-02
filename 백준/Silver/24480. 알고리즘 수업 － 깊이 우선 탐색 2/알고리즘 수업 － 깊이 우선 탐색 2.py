import sys
input=sys.stdin.readline
from collections import deque
from collections import defaultdict
sys.setrecursionlimit(200000)
def dfs(V, E, R):
    global cnt
    global visited
    cnt+=1
    visited[R] = cnt
    
    for x in E[R]:
        if visited[x] == 0:
            dfs(V, E, x)
    

n, m, R = map(int, input().split())
V = list(range(1, n+1))
E = [[] for _ in range(n+1)]
for _ in range(m):
    u,v=map(int, input().split())
    E[u].append(v)
    E[v].append(u)

for e in E:
    e.sort(reverse=True)
visited = [0]*(len(V)+1)
cnt = 0
dfs(V, E, R)
print('\n'.join(map(str,visited[1:])))