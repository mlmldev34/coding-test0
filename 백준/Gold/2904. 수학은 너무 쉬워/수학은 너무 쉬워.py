def num_prime(n):
    arr = [1]
    d = 2
    while d*d<=n:
        while n%d==0:
            arr.append(d)
            n//=d
        d+=1
    if n>1:
        arr.append(n)
    return arr
    
import math
import sys
from collections import Counter
input = sys.stdin.readline

n = int(input())
arr = list(map(int, input().split()))
r = 0

countArr = [dict(Counter(num_prime(i))) for i in arr]
primeArr = [x for row in [num_prime(i) for i in arr] for x in row]
countP = dict(Counter(primeArr))

newP = {k: v//n for k,v in countP.items() if v//n!=0}
mul_P = [k**v for k, v in newP.items()]
result = 1
for i in mul_P:
    result *= i
tmp = {k: 0 for k in countP.keys()}
for item in newP.keys():
    for c in countArr:
        if item not in c:
            tmp[item] += newP[item]
        elif c[item]<newP[item]:
            tmp[item] += abs(c[item] - newP[item])

r = sum(tmp.values())
if result == math.gcd(*arr):
    print(result, 0)
else:
    print(result, r)