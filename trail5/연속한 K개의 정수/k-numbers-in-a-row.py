N, K, B = map(int, input().split())
missing = [int(input()) for _ in range(B)]

# Please write your code here.
import sys
arr = [0]*(N+1)
for m in missing:
    arr[m] = 1

mssd = [0]*(N+1)
for i in range(1, N+1):
    mssd[i] = mssd[i-1]
    if arr[i]:
        mssd[i] += 1

MIN = sys.maxsize
for i in range(N+1-K):
    now = mssd[i+K]-mssd[i]
    MIN = min(MIN, now)
print(MIN)