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
        
    bin = int(tmp, 2)
    
    if has_super[bin]:
        out.append('WellKnown')
        prev = 1
    else:
        out.append('AdHoc')
        prev = 0
        has_super[bin] = True
        stack = [bin]
        while stack:
            curr = stack.pop()
            temp = curr
            while temp:
                lowbit = temp & -temp
                nxt = curr ^ lowbit
                if not has_super[nxt]:
                    has_super[nxt] = True
                    stack.append(nxt)
                temp ^= lowbit

sys.stdout.write('\n'.join(out) + '\n')