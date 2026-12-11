N, M, Q = map(int, input().split())
names = input().split()

command = []
a = []
b = []
c = []

for _ in range(Q):
    line = input().split()
    cmd = int(line[0])
    command.append(cmd)

    if cmd == 1:
        a.append(line[1])
        b.append(line[2])
        c.append("")
    elif cmd == 2:
        a.append(line[1])
        b.append("")
        c.append("")
    else:
        a.append(line[1])
        b.append(line[2])
        c.append(line[3])

# Please write your code here.
name_to_id = {name: idx for idx, name in enumerate(names)}

prev = [-1] * N
nxt = [-1] * N
node_line = [-1] * N
head = [-1] * M
tail = [-1] * M

X = N // M

for i in range(N):
    line_idx = i // X
    pos = i % X
    node_line[i] = line_idx

    if pos == 0:
        head[line_idx] = i
    else:
        prev[i] = i - 1
        nxt[i - 1] = i

    if pos == X - 1:
        tail[line_idx] = i


def detach_single(u):
    l = node_line[u]
    p = prev[u]
    n = nxt[u]

    if p != -1:
        nxt[p] = n
    else:
        head[l] = n

    if n != -1:
        prev[n] = p
    else:
        tail[l] = p

    prev[u] = -1
    nxt[u] = -1
    node_line[u] = -1


def insert_before(target_u, pivot_v):
    l = node_line[pivot_v]
    p = prev[pivot_v]

    node_line[target_u] = l
    prev[target_u] = p
    nxt[target_u] = pivot_v

    if p != -1:
        nxt[p] = target_u
    else:
        head[l] = target_u

    prev[pivot_v] = target_u


def detach_range(start_u, end_v):
    l = node_line[start_u]
    p = prev[start_u]
    n = nxt[end_v]

    if p != -1:
        nxt[p] = n
    else:
        head[l] = n

    if n != -1:
        prev[n] = p
    else:
        tail[l] = p

    prev[start_u] = -1
    nxt[end_v] = -1


def insert_range_before(start_u, end_v, pivot_c):
    l = node_line[pivot_c]
    p = prev[pivot_c]

    cur = start_u
    while cur != -1:
        node_line[cur] = l
        if cur == end_v:
            break
        cur = nxt[cur]

    prev[start_u] = p
    nxt[end_v] = pivot_c

    if p != -1:
        nxt[p] = start_u
    else:
        head[l] = start_u

    prev[pivot_c] = end_v


for idx in range(Q):
    cmd = command[idx]
    if cmd == 1:
        u = name_to_id[a[idx]]
        v = name_to_id[b[idx]]
        detach_single(u)
        insert_before(u, v)
    elif cmd == 2:
        u = name_to_id[a[idx]]
        detach_single(u)
    else:
        u = name_to_id[a[idx]]
        v = name_to_id[b[idx]]
        w = name_to_id[c[idx]]
        detach_range(u, v)
        insert_range_before(u, v, w)

out_lines = []
for l in range(M):
    cur = head[l]
    if cur == -1:
        out_lines.append("-1")
    else:
        row = []
        while cur != -1:
            row.append(names[cur])
            cur = nxt[cur]
        out_lines.append(" ".join(row))

print("\n".join(out_lines))