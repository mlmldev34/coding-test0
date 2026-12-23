import sys
input = sys.stdin.readline

n,k,a,b = map(int, input().split())
r = 0
idx = 0
arr=[k for _ in range(n)]

while 0 not in arr:
    r+=1
    for _ in range(a):
        if idx > n-1:
            idx = 0
        arr[idx]+=b
        idx+=1
    arr = [i-1 for i in arr]
print(r)