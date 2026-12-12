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

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def update_head(old_node, new_node):
    for idx in range(M):
        if head[idx] is old_node:
            head[idx] = new_node

def move(h, t, target):
    if h.prev:
        h.prev.next = t.next
    else:
        update_head(h, t.next)
    if t.next:
        t.next.prev = h.prev
    h.prev = target.prev
    t.next = target
    if target.prev:
        target.prev.next = h
    else:
        update_head(target, h)
    target.prev = t

node = [None]+[Node(i) for i in range(1, N+1)]
head = [0] * M
for i in range(M):
    s = line_size[i]
    l = line[i]
    for man in range(s):
        if not (man == 0 or man == s-1):
            node[l[man]].prev = node[l[man-1]]
            node[l[man]].next = node[l[man+1]]
        else:
            if man == 0:
                head[i] = node[l[man]]
                node[l[man]].next = node[l[man+1]]
            else:
                node[l[man]].prev = node[l[man-1]]

for i in range(Q):
    c = cmd[i]
    if c[0] == 1:
        move(node[c[1]], node[c[1]], node[c[2]])
    elif c[0] == 2:
        if node[c[1]].prev:
            node[c[1]].prev.next = node[c[1]].next
        else:
            update_head(node[c[1]], node[c[1]].next)
        if node[c[1]].next:
            node[c[1]].next.prev = node[c[1]].prev
    else:
        move(node[c[1]], node[c[2]], node[c[3]])
#for n in node:
#    print(n.data, n.prev.data if n.prev else '', n.next.data if n.next else '')
for h in head:
    cur = h
    if cur:
        while cur:
            print(cur.data, end = ' ')
            cur = cur.next
        print()
    else:
        print(-1)