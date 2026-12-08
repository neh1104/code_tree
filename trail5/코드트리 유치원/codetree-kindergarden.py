Q = int(input())

option = []
a = []
b = []

for _ in range(Q):
    query = list(map(int, input().split()))
    option.append(query[0])
    if query[0] == 1 or query[0] == 2:
        a.append(query[1])
        b.append(query[2])
    else:
        a.append(query[1])
        b.append(0)

# Please write your code here.


class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


node = [None, Node(1)]
last = 1


def make_node(last, B):
    global node

    new_nodes = [Node(i) for i in range(last + 1, last + B + 1)]
    node.extend(new_nodes)

    for i in range(B - 1):
        new_nodes[i].next = new_nodes[i + 1]
        new_nodes[i + 1].prev = new_nodes[i]

    return new_nodes[0], new_nodes[-1]


for i in range(Q):
    o, A, B = option[i], a[i], b[i]

    if o in (1, 2):
        h, t = make_node(last, B)

        if o == 1:
            nxt = node[A].next

            node[A].next = h
            h.prev = node[A]
            t.next = nxt

            if nxt:
                nxt.prev = t

        else:
            prv = node[A].prev

            node[A].prev = t
            t.next = node[A]
            h.prev = prv

            if prv:
                prv.next = h

        last += B

    else:
        if node[A].prev is None or node[A].next is None:
            print(-1)
        else:
            print(node[A].prev.data, node[A].next.data)
