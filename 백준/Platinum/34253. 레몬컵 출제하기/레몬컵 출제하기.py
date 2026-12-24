import sys
input = sys.stdin.readline

n, k = map(int, input().split())
has_super = [False] * (1 << k)

prev = 0
out = []

for i in range(n):
    tmp = input().rstrip()
    if i > 0 and prev == 0:
        tmp = tmp[::-1]
        
    target = int(tmp, 2)
    
    if has_super[target]:
        out.append('WellKnown')
        prev = 1
    else:
        out.append('AdHoc')
        prev = 0
        sub = target
        while sub:
            if not has_super[sub]:
                has_super[sub] = True
            sub = (sub - 1) & target
        has_super[0] = True

sys.stdout.write('\n'.join(out) + '\n')