import sys

input = sys.stdin.readline

n, m, k = map(int, input().split())
grid = [input().strip() for _ in range(n)]
queries = [tuple(map(int, input().split())) for _ in range(k)]

arr = [[[0] * (m + 1) for _ in range(n + 1)] for _ in range(3)]

for s in range(3):
    target = chr(ord('a') + s)
    for i in range(1, n + 1):
        row = grid[i - 1]
        for j in range(1, m + 1):
            add = 1 if row[j - 1] == target else 0
            arr[s][i][j] = (
                arr[s][i - 1][j]
                + arr[s][i][j - 1]
                - arr[s][i - 1][j - 1]
                + add
            )

out = []
for r1, c1, r2, c2 in queries:
    counts = [
        arr[s][r2][c2]
        - arr[s][r1 - 1][c2]
        - arr[s][r2][c1 - 1]
        + arr[s][r1 - 1][c1 - 1]
        for s in range(3)
    ]
    out.append(" ".join(map(str, counts)))

print("\n".join(out))