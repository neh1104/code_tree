n, q = map(int, input().split())

points = [tuple(map(int, input().split())) for _ in range(n)]
queries = [tuple(map(int, input().split())) for _ in range(q)]

# Please write your code here.
x_set = set()
y_set = set()

for i in range(n):
    x_set.add(points[i][0])
    y_set.add(points[i][1])

xs = sorted(x_set)
ys = sorted(y_set)

x_idx = {x: i+1 for i, x in enumerate(xs)}
y_idx = {y: i+1 for i, y in enumerate(ys)}

nx = len(xs)+1; ny = len(ys)+1
arr = [[0]*(ny) for _ in range(nx)]

for x, y in points:
    arr[x_idx[x]][y_idx[y]] += 1

# print(*arr, sep = '\n')
Sum = [[0]*(ny) for _ in range(nx)]

for i in range(1, nx):
    for j in range(1, ny):
        Sum[i][j] = (Sum[i-1][j]
                    +Sum[i][j-1]
                    -Sum[i-1][j-1]
                    +arr[i][j])

from bisect import bisect_left, bisect_right

for x1, y1, x2, y2 in queries:
    x1 = bisect_left(xs, x1) + 1
    y1 = bisect_left(ys, y1) + 1
    x2 = bisect_right(xs, x2)
    y2 = bisect_right(ys, y2)

    ans = (Sum[x2][y2]
          -Sum[x2][y1-1]
          -Sum[x1-1][y2]
          +Sum[x1-1][y1-1])
    print(ans)