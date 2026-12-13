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

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def change_head(a, b):
    for i in range(M):
        if head[i] == a:
            head[i] = b

def detach(a, b):
    if a.prev:
        a.prev.next = b.next
    else:
        change_head(a, b.next)
    if b.next:
        b.next.prev = a.prev

def insert(a, b, t):
    if t.prev:
        t.prev.next = a
    else:
        change_head(t, a)
    a.prev = t.prev
    b.next = t
    t.prev = b

head = [0]*M
node = {i : Node(i) for i in names}
X = N//M
for i in range(N):
    man = names[i]
    if i % X == 0:
        head[i // X] = node[man]
    if i % X != 0:
        node[man].prev = node[names[i-1]]
    if i % X != X - 1:
        node[man].next = node[names[i+1]]
        
for i in range(Q):
    q = command[i]
    A = a[i]
    B = b[i]
    C = c[i]
    if q == 1:
        detach(node[A], node[A])
        insert(node[A], node[A], node[B])
    elif q == 2:
        detach(node[A], node[A])
    else:
        detach(node[A], node[B])
        insert(node[A], node[B], node[C])
#print(*[i.data for i in head])
for h in head:
    cur = h
    if cur:
        while cur:
            print(cur.data, end = ' ')
            cur = cur.next
        print()
    else:
        print(-1)