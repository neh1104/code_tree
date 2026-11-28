S_init = input()
N = int(input())

command = []
S_value = []

for _ in range(N):
    line = input().split()
    cmd = int(line[0])
    command.append(cmd)
    if cmd == 1 or cmd == 2:
        S_value.append(line[1])
    else:
        S_value.append("")

# Please write your code here.
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def insert_p(cur, data):
    new_node = Node(data)
    new_node.next = cur
    new_node.prev = cur.prev
    cur.prev = new_node
    if new_node.prev:
        new_node.prev.next = new_node

def insert_n(cur, data):
    new_node = Node(data)
    new_node.next = cur.next
    new_node.prev = cur
    cur.next = new_node
    if new_node.next:
        new_node.next.prev = new_node

def print_node(cur):
    print(cur.prev.data if cur.prev != None else '(Null)', end = ' ')
    print(cur.data, end = ' ')
    print(cur.next.data if cur.next != None else '(Null)')

cur = Node(S_init)
for i in range(N):
    c = command[i]
    d = S_value[i]
    if c == 1:
        insert_p(cur, d)
    elif c == 2:
        insert_n(cur, d)
    elif c == 3:
        if cur.prev:
            cur = cur.prev
    else:
        if cur.next:
            cur = cur.next
    print_node(cur)
