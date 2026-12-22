n, k = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

size = 2 * n - 1
prefix = [[0] * (size + 1) for _ in range(size + 1)]

for i in range(n):
    for j in range(n):
        r = i + j + 1
        c = i - j + n
        prefix[r][c] = board[i][j]

for r in range(1, size + 1):
    row = prefix[r]
    prev_row = prefix[r - 1]
    for c in range(1, size + 1):
        row[c] += row[c - 1] + prev_row[c] - prev_row[c - 1]

ans = 0
for i in range(n):
    for j in range(n):
        r = i + j + 1
        c = i - j + n

        r1 = max(1, r - k)
        r2 = min(size, r + k)
        c1 = max(1, c - k)
        c2 = min(size, c + k)

        total = (
            prefix[r2][c2]
            - prefix[r1 - 1][c2]
            - prefix[r2][c1 - 1]
            + prefix[r1 - 1][c1 - 1]
        )
        if total > ans:
            ans = total

print(ans)