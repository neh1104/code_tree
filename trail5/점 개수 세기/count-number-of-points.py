n, q = map(int, input().split())
points = list(map(int, input().split()))
queries = [tuple(map(int, input().split())) for _ in range(q)]

# Please write your code here.
from sortedcontainers import SortedSet

points = SortedSet(points)
points.add(float('inf'))

nums = {x: i for i, x in enumerate(points)}

for a, b in queries:
    ai = nums[points[points.bisect_left(a)]]
    bi = nums[points[points.bisect_right(b)]]
    print(bi-ai)