import sys
input = sys.stdin.readline

n = int(input())
arr = sorted(list(map(int, input().split())))

count = 0

for i in range(n):
    target = arr[i]
    start, end = 0, n-1
    while start < end:
        if start == i:
            start += 1
            continue
        if end == i:
            end -= 1
            continue
        tmp = arr[start] + arr[end]
        if tmp == target:
            count += 1
            break
        elif tmp > target:
            end -= 1
        else:
            start += 1
print(count)