import math

def diff_steps(arr):
    all = []
    curr = arr[:]
    all.append(curr)
    while len(curr) > 1:
        curr = [curr[i + 1] - curr[i] for i in range(len(curr) - 1)]
        all.append(curr)
    return all
    
import sys
input = sys.stdin.readline

n,k=map(int,input().split())

MOD = 1000000007
r = 1
idx = 1

data = [i**k for i in range(1,k+2)]
all = diff_steps(data)
    
s_n = sum([all[j][0]*math.comb(n,j+1) for j in range(k+1)])
print(s_n%MOD)