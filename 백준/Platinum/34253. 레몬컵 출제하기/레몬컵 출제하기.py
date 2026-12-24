Max_bit = 20
has_super = [False]*(1<<Max_bit)

import sys
input = sys.stdin.readline

n,k = map(int, input().split())
s = []
z = 0
result = [0]*(n+1)
for i in range(1,n+1):
    tmp = input()
    if i==1:
        z=0
    else:
        if result[i-1]==1:
            z=0
        else:
            z=1
    bin = int(tmp if z==0 else tmp[::-1], 2)
    a = has_super[bin]

    if not a:
        sub = bin
        while sub:
            has_super[sub] = True
            sub = (sub-1)&bin
        has_super[0] = True
    
    result[i]=int(a)
    print('WellKnown' if a else 'AdHoc')
    if bin not in s:
        s.append(bin)