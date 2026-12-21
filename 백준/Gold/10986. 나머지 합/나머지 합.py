import sys
from collections import Counter
input = sys.stdin.readline

n, m = map(int,input().split())
arr = list(map(int, input().split()))
count = 0

prefix = [0] * (n+1)
mod = [0]
for i in range(1, n+1):
    prefix[i] = prefix[i-1]+arr[i-1]
    mod.append(prefix[i]%m)

for i in list(dict(Counter(mod)).values()):
    count += i*(i-1)//2

print(count)