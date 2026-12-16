n, k = map(int, input().split())
arr = list(map(int, input().split()))

# Please write your code here.

sum = [0]*(n+1)

for i in range(1, n+1):
    sum[i] = sum[i-1]+arr[i-1]

cnt = 0
for i in range(1, n+1):
    for j in range(i):
        if sum[i]-sum[j] == k:
            cnt += 1

print(cnt)