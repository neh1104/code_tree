import sys

input = sys.stdin.readline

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

def insert_prev(h, t, y, J):
    h.prev = y.prev
    if y.prev is not None:
        y.prev.next = h
    t.next = y
    y.prev = t
    if heads[J] is y:
        heads[J] = h

def insert_next(h, t, y, J):
    h.prev = y
    t.next = y.next
    if y.next is not None:
        y.next.prev = t
    y.next = h
    if tails[J] is y:
        tails[J] = t

def new_move(h, t, J):
    h.prev = None
    t.next = None
    heads[J] = h
    tails[J] = t

nodes = [None] + [Node(i) for i in range(1, N + 1)]
for i in range(1, N):
    nodes[i].next = nodes[i + 1]
    nodes[i + 1].prev = nodes[i]

heads = [None] * (K + 1)
tails = [None] * (K + 1)

heads[1] = nodes[1]
tails[1] = nodes[N]

for q in range(Q):
    T = type_arr[q]
    I = i_arr[q]
    J = j_arr[q]

    if heads[I] is None:
        continue

    if T == 1:
        target = heads[I]
        if heads[I] is tails[I]:
            heads[I] = None
            tails[I] = None
        else:
            heads[I] = heads[I].next
            heads[I].prev = None
        target.prev = None
        target.next = None

        if heads[J] is None:
            new_move(target, target, J)
        else:
            insert_next(target, target, tails[J], J)

    elif T == 2:
        target = tails[I]
        if heads[I] is tails[I]:
            heads[I] = None
            tails[I] = None
        else:
            tails[I] = tails[I].prev
            tails[I].next = None
        target.prev = None
        target.next = None

        if heads[J] is None:
            new_move(target, target, J)
        else:
            insert_prev(target, target, heads[J], J)

    elif T == 3:
        if I == J:
            continue
        h, t = heads[I], tails[I]
        heads[I] = None
        tails[I] = None

        if heads[J] is None:
            new_move(h, t, J)
        else:
            insert_prev(h, t, heads[J], J)

    elif T == 4:
        if I == J:
            continue
        h, t = heads[I], tails[I]
        heads[I] = None
        tails[I] = None

        if heads[J] is None:
            new_move(h, t, J)
        else:
            insert_next(h, t, tails[J], J)

for k in range(1, K + 1):
    res = []
    cur = heads[k]
    while cur is not None:
        res.append(str(cur.val))
        cur = cur.next
    if not res:
        print(0)
    else:
        print(f"{len(res)} {' '.join(res)}")