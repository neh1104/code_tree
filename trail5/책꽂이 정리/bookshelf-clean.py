N, K = map(int, input().split())
Q = int(input())
type_arr = []
i_arr = []
j_arr = []
for _ in range(Q):
    t, x, y = map(int, input().split())
    type_arr.append(t)
    i_arr.append(x)
    j_arr.append(y)

# Please write your code here.


class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

nodes = [None] + [Node(i) for i in range(1, N + 1)]

for i in range(1, N):
    nodes[i].next = nodes[i + 1]
    nodes[i + 1].prev = nodes[i]

heads = [None] * (K + 1)
tails = [None] * (K + 1)

heads[1] = nodes[1]
tails[1] = nodes[N]

def detach(J, x):
    if x.prev:
        x.prev.next = x.next
    else:
        heads[J] = x.next

    if x.next:
        x.next.prev = x.prev
    else:
        tails[J] = x.prev

    x.prev = None
    x.next = None


def insert_before(J, h, t):
    y = heads[J]

    if y is None:
        heads[J] = h
        tails[J] = t
    else:
        t.next = y
        y.prev = t
        heads[J] = h


def insert_after(J, h, t):
    y = tails[J]

    if y is None:
        heads[J] = h
        tails[J] = t
    else:
        y.next = h
        h.prev = y
        tails[J] = t


for q in range(Q):
    T = type_arr[q]
    I = i_arr[q]
    J = j_arr[q]

    if heads[I] is None:
        continue

    if T in (1, 2):
        x = heads[I] if T == 1 else tails[I]
        detach(I, x)

        if T == 1:
            insert_after(J, x, x)
        else:
            insert_before(J, x, x)

    else:
        if I == J:
            continue

        h, t = heads[I], tails[I]
        heads[I] = None
        tails[I] = None

        if T == 3:
            insert_before(J, h, t)
        else:
            insert_after(J, h, t)


for k in range(1, K + 1):
    res = []
    cur = heads[k]

    while cur:
        res.append(str(cur.val))
        cur = cur.next

    if res:
        print(len(res), *res)
    else:
        print(0)
