import sys
input = sys.stdin.readline

n,k = map(int, input().split())
s = []
z = [0]*(n+1)
result = [0]*(n+1)
for i in range(1,n+1):
    tmp = input()
    if i==1:
        z[i]=0
    else:
        if result[i-1]==1:
            z[i]=0
        else:
            z[i]=1
    bin = int(tmp if z[i]==0 else tmp[::-1], 2)
    a = True in [(bin & k) == bin for k in s]
    result[i]=int(a)
    print('WellKnown' if a else 'AdHoc')
    if bin not in s:
        s.append(bin)