N, M, Q = map(int, input().split())

line = [[0] * 100000 for _ in range(10)]
line_size = [0] * 10
cmd = [[0] * 4 for _ in range(10000)]

for i in range(M):
    nums = list(map(int, input().split()))
    if nums[0] == -1:
        line_size[i] = 0
        continue
    line_size[i] = nums[0]
    for j in range(nums[0]):
        line[i][j] = nums[j + 1]

for i in range(Q):
    query = list(map(int, input().split()))
    cmd[i][0] = query[0]
    if query[0] == 1:
        cmd[i][1] = query[1]
        cmd[i][2] = query[2]
    elif query[0] == 2:
        cmd[i][1] = query[1]
    elif query[0] == 3:
        cmd[i][1] = query[1]
        cmd[i][2] = query[2]
        cmd[i][3] = query[3]

# Please write your code here.

prev_node = [0] * (N + 1)
next_node = [0] * (N + 1)
head = [-1] * M
tail = [-1] * M

def detach(a, b):
    p, n = prev_node[a], next_node[b]

    if p:
        next_node[p] = n
    else:
        for i in range(M):
            if head[i] == a:
                head[i] = n
                break

    if n:
        prev_node[n] = p
    else:
        for i in range(M):
            if tail[i] == b:
                tail[i] = p
                break

    prev_node[a] = 0
    next_node[b] = 0

def insert_before(c, a, b):
    p = prev_node[c]

    prev_node[a] = p
    next_node[b] = c
    prev_node[c] = b

    if p:
        next_node[p] = a
    else:
        for i in range(M):
            if head[i] == c:
                head[i] = a
                break

for i in range(M):
    if line_size[i] == 0:
        continue

    head[i] = line[i][0]
    tail[i] = line[i][-1]

    for j in range(line_size[i] - 1):
        a, b = line[i][j], line[i][j + 1]
        next_node[a] = b
        prev_node[b] = a

for q in cmd:
    op = q[0]

    if op == 1:
        a, b = q[1], q[2]

        if a == b or next_node[a] == b:
            continue

        detach(a, a)
        insert_before(b, a, a)

    elif op == 2:
        a = q[1]
        detach(a, a)

    elif op == 3:
        a, b, c = q[1], q[2], q[3]

        if a == c or b == c:
            continue

        cur = a
        while cur != 0 and cur != b and cur != c:
            cur = next_node[cur]

        if cur == c:
            continue

        detach(a, b)
        insert_before(c, a, b)
out = []

for i in range(M):
    cur = head[i]
    row = []

    while cur:
        row.append(str(cur))
        cur = next_node[cur]

    out.append(" ".join(row) if row else "-1")

print("\n".join(out))
