import sys
input=sys.stdin.readline
from fractions import Fraction

n=int(input())

for i in range(n):
    eq1=input()
    eq2=input()
    sign = 1
    if i<n-1:
        input()
    eq1a,eq1b=eq1.split(' = ')
    # eq1 좌우변 처리
    eq1_e = [0]*3
    for k in eq1a.split():
        if k == '+':
            sign = 1
            continue
        elif k=='-':
            sign = -1
            continue
        if 'x' in k:
            eq1_e[0] += sign * int(k[:-1] + '1' if k[:-1] in ('-', '') else k[:-1])
        if 'y' in k:
            eq1_e[1] += sign * int(k[:-1] + '1' if k[:-1] in ('-', '') else k[:-1])
        if 'x' not in k and 'y' not in k and k!="+":
            eq1_e[2]-=sign*int(k)
    
    sign = 1
    for k in eq1b.split():
        if k == '+':
            sign = 1
            continue
        elif k=='-':
            sign = -1
            continue
        if 'x' in k:
            eq1_e[0] -= sign * int(k[:-1] + '1' if k[:-1] in ('-', '') else k[:-1])
        if 'y' in k:
            eq1_e[1] -= sign * int(k[:-1] + '1' if k[:-1] in ('-', '') else k[:-1])
        if 'x' not in k and 'y' not in k and k!="+":
            eq1_e[2]+=sign*int(k)
            
    eq2a,eq2b=eq2.split(' = ')
    # eq2 좌우변 처리
    eq2_e = [0]*3
    sign = 1
    for k in eq2a.split():
        if k == '+':
            sign = 1
            continue
        elif k=='-':
            sign = -1
            continue
        if 'x' in k:
            eq2_e[0] += sign * int(k[:-1] + '1' if k[:-1] in ('-', '') else k[:-1])
        if 'y' in k:
            eq2_e[1] += sign * int(k[:-1] + '1' if k[:-1] in ('-', '') else k[:-1])
        if 'x' not in k and 'y' not in k and k!="+":
            eq2_e[2]-=sign*int(k)
    
    sign = 1
    for k in eq2b.split():
        if k == '+':
            sign = 1
            continue
        elif k=='-':
            sign = -1
            continue
        if 'x' in k:
            eq2_e[0] -= sign * int(k[:-1] + '1' if k[:-1] in ('-', '') else k[:-1])
        if 'y' in k:
            eq2_e[1] -= sign * int(k[:-1] + '1' if k[:-1] in ('-', '') else k[:-1])
        if 'x' not in k and 'y' not in k and k!="+":
            eq2_e[2]+=sign*int(k)
            
    D=eq1_e[0]*eq2_e[1]-eq1_e[1]*eq2_e[0]
    if D!=0:
        print(Fraction(eq1_e[2]*eq2_e[1]-eq1_e[1]*eq2_e[2],D))
        print(Fraction(eq1_e[0]*eq2_e[2]-eq1_e[2]*eq2_e[0],D))
    else:
        if eq1_e[1]==0 and eq2_e[1]==0 and eq1_e[0]*eq2_e[2] == eq2_e[0]*eq1_e[2]:
            if eq1_e[0]!=0:    
                print(Fraction(eq1_e[2], eq1_e[0]))
            elif eq2_e[0]!=0:
                print(Fraction(eq2_e[2], eq2_e[0]))
            else:
                print("don\'t know")
            print("don\'t know")
        elif eq1_e[0]==0 and eq2_e[0]==0 and eq1_e[1]*eq2_e[2] == eq2_e[1]*eq1_e[2]:
            print("don\'t know") 
            if eq1_e[1]!=0:    
                print(Fraction(eq1_e[2], eq1_e[1]))
            elif eq2_e[1]!=0:
                print(Fraction(eq2_e[2], eq2_e[1]))
            else:
                print("don\'t know") 
        else:
            print("don\'t know\ndon\'t know")
    print()