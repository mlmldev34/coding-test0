import sys
input=sys.stdin.readline
arr=[0]*26
s=input().strip()
for i in s:
    arr[ord(i)-65]+=1
n=sum(arr)
isPalin=True
r=["0"]*n
k=0

if n%2==0:
    for i in arr:
        if i%2!=0:
            isPalin=False
            break
    if isPalin:
        for i in range(26):
            if arr[i]>0:
                for _ in range(arr[i]//2):
                    r[k]=chr(i+65)
                    r[-1-k]=chr(i+65)
                    k+=1
else:
    tmp=0
    idx=0
    for d,i in enumerate(arr):
        if i%2!=0:
            tmp+=1
            idx=d
    if tmp!=1:
        isPalin=False
    if isPalin:
        for i in range(26):
            if arr[i]>0:
                for _ in range(arr[i]//2):
                    r[k]=chr(i+65)
                    r[-1-k]=chr(i+65)
                    k+=1
                if i==idx:
                    r[n//2]=chr(i+65)
if not isPalin:
    print("I\'m Sorry Hansoo")
else:
    print(''.join(r))