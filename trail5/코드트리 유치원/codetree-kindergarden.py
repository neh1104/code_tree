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
def make_node(last, B):
    global node
    node += [Node(i) for i in range(last+1, last+B+1)]
    for i in range(last+2, last+B):
        node[i].next = node[i+1]
        node[i].prev = node[i-1]
    if B != 1:
        node[last+1].next = node[last+2]
        node[last+B].prev = node[last+B-1]

node = [None]+[Node(1)]
last = 1
for i in range(Q):
    o, A, B = option[i], a[i], b[i]
    if o in [1, 2]:
        make_node(last, B)
        if o == 1:
            if node[A].next:
                node[A].next.prev = node[last+B]
            node[last+B].next = node[A].next
            node[A].next = node[last+1]
            node[last+1].prev = node[A]
        else:
            if node[A].prev:
                node[A].prev.next = node[last+1]
            node[last+B].next = node[A]
            node[last+1].prev = node[A].prev
            node[A].prev = node[last+B]
        last += B
    else:
        if node[A].prev == None or node[A].next == None:
            print(-1)
        else:
            print(node[A].prev.data, node[A].next.data)

#print(*[i.data for i in node[1:]])