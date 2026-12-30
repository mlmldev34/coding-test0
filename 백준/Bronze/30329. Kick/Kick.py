import sys
input=sys.stdin.readline

s=input()
r=0
for i in range(len(s)):
    if i+4>len(s):
        break
    r+=int(s[i:i+4]=="kick")
print(r)