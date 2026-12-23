def num_prime(n):
    arr = []
    d = 2
    while d*d<=n:
        while n%d==0:
            arr.append(d)
            n//=d
        d+=1
    if n>1:
        arr.append(n)
    return arr

import sys
input = sys.stdin.readline

n = int(input())
p_arr = num_prime(n)
p_num = len(list(set(p_arr)))

if n>=6:
    tmp3 = 0
    tmp2 = 0
    
    if n-(n//3)*3 == 1:
        tmp3 = n//3-1
        tmp2 = 2
    else:
        tmp3 = n//3
        if tmp3*3<n:
            tmp2 = 1
    r_a = tmp3 + tmp2
else:
    if n<=3:
        r_a = 1
    else:
        r_a = 2

if len(p_arr)==1:
    r_b = 1
elif p_num == 1:
    r_b = len(p_arr)
    if p_arr.count(2)>1:
        r_b -= p_arr.count(2)//2
elif p_num >= 1:
    r_b = len(p_arr)
    if p_arr.count(2)>1:
        r_b -= p_arr.count(2)//2
else:
    r_b = 1

print(r_a, r_b)