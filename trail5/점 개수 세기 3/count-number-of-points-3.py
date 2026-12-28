n, q = map(int, input().split())
points = list(map(int, input().split()))
queries = [tuple(map(int, input().split())) for _ in range(q)]

# Please write your code here.
from sortedcontainers import SortedSet

nums = SortedSet(points)

mapper = dict()
for i in range(n):
    mapper[nums[i]] = i

result = []
for a, b in queries:
    new_a, new_b = mapper[a], mapper[b]
    result.append(new_b-new_a+1)

print(*result, sep = '\n')