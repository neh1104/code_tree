n, q = map(int, input().split())
points = list(map(int, input().split()))
queries = [tuple(map(int, input().split())) for _ in range(q)]

# Please write your code here.

import bisect

points.sort()

out = []
for a, b in queries:
    left = bisect.bisect_left(points, a)
    right = bisect.bisect_right(points, b)
    print(right - left)