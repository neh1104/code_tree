import sys
input = sys.stdin.readline

n, k = map(int, input().split())
arr = list(map(int, input().split()))

# Please write your code here.
prefix_sum = [0] * (n + 1)
for i in range(n):
    prefix_sum[i + 1] = prefix_sum[i] + arr[i]

ans = -float('inf')
for i in range(k, n + 1):
    ans = max(ans, prefix_sum[i] - prefix_sum[i - k])

print(int(ans))