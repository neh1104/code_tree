n = int(input())
arr = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.
prefix = [[0] * n for _ in range(n + 1)]
for r in range(n):
    row_p = prefix[r + 1]
    row_prev = prefix[r]
    row_a = arr[r]
    for c in range(n):
        row_p[c] = row_prev[c] + row_a[c]

def find_max(r1, r2):
    top = prefix[r1]
    bot = prefix[r2+1]
    
    cur = bot[0] - top[0]
    best = cur
    for i in range(1, n):
        x = bot[i] - top[i]
        cur = x if x > cur + x else cur+x
        if cur > best:
            best = cur
    return best

MAX = float('-inf')

for r2 in range(n):
    for r1 in range(r2+1):
        MAX = max(MAX, find_max(r1, r2))
print(MAX)