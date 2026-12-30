import sys
input=sys.stdin.readline

n=int(input())
dic=[0]*10000
for _ in range(n):
    x=int(input().strip())
    dic[x-1]+=1
for i in range(10000):
    for _ in range(dic[i]):
        print(i+1)