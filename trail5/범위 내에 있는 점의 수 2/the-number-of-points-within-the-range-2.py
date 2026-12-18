import sys

input = sys.stdin.readline

MAX_X = 1_000_000

n, q = map(int, input().split())
points = list(map(int, input().split()))
ranges = [tuple(map(int, input().split())) for _ in range(q)]

exist = [0] * (MAX_X + 1)
for p in points:
    exist[p] = 1

prefix = [0] * (MAX_X + 1)
prefix[0] = exist[0]
for i in range(1, MAX_X + 1):
    prefix[i] = prefix[i - 1] + exist[i]

out = []
for a, b in ranges:
    if a == 0:
        out.append(str(prefix[b]))
    else:
        out.append(str(prefix[b] - prefix[a - 1]))

print("\n".join(out))