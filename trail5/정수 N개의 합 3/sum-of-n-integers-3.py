n, k = map(int, input().split())
arr = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

s = [[0]*(n+1) for _ in range(n+1)]

for i in range(1, n+1):
    for j in range(1, n+1):
        s[i][j] = s[i-1][j]+s[i][j-1]-s[i-1][j-1]+arr[i-1][j-1]
MAX = 0
for i in range(k, n+1):
    for j in range(k, n+1):
        wd = s[i][j]-s[i-k][j]-s[i][j-k]+s[i-k][j-k]
        MAX = max(MAX, wd)
print(MAX)