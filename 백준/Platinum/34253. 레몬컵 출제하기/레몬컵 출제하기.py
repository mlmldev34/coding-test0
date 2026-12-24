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
    a = bin in s
    if not a:
        for item in s:
            a = (bin & item) == bin
            if a:
                break
    result[i]=int(a)
    print('WellKnown' if a else 'AdHoc')
    if bin not in s:
        s.append(bin)