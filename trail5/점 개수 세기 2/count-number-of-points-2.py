import sys
from bisect import bisect_left, bisect_right

input = sys.stdin.readline


def solve() -> None:
    n, q = map(int, input().split())
    points = []
    xs_set = set()
    ys_set = set()

    for _ in range(n):
        x, y = map(int, input().split())
        points.append((x, y))
        xs_set.add(x)
        ys_set.add(y)

    queries = []
    for _ in range(q):
        x1, y1, x2, y2 = map(int, input().split())
        queries.append((x1, y1, x2, y2))

    xs = sorted(xs_set)
    ys = sorted(ys_set)

    x_idx = {x: i + 1 for i, x in enumerate(xs)}
    y_idx = {y: i + 1 for i, y in enumerate(ys)}

    nx, ny = len(xs), len(ys)
    grid = [[0] * (ny + 1) for _ in range(nx + 1)]

    for x, y in points:
        grid[x_idx[x]][y_idx[y]] += 1

    # 2D Prefix Sum
    pref = [[0] * (ny + 1) for _ in range(nx + 1)]
    for i in range(1, nx + 1):
        row_pref = pref[i]
        prev_pref = pref[i - 1]
        row_grid = grid[i]
        running = 0
        for j in range(1, ny + 1):
            running += row_grid[j]
            row_pref[j] = prev_pref[j] + running

    out = []
    for x1, y1, x2, y2 in queries:
        lx = bisect_left(xs, x1) + 1
        rx = bisect_right(xs, x2)
        ly = bisect_left(ys, y1) + 1
        ry = bisect_right(ys, y2)

        if lx > rx or ly > ry:
            out.append("0")
            continue

        ans = (
            pref[rx][ry]
            - pref[lx - 1][ry]
            - pref[rx][ly - 1]
            + pref[lx - 1][ly - 1]
        )
        out.append(str(ans))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()