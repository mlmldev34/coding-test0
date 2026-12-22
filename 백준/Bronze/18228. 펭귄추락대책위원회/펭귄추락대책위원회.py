import sys
input = sys.stdin.readline

n = int(input())
arr = list(map(int, input().split()))

arr_l = arr[:arr.index(-1)]
arr_r = arr[arr.index(-1)+1:]

print(min(arr_l)+min(arr_r))