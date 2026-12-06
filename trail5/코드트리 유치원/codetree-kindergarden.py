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


nodes = {1: Node(1)}
next_num = 2
out = []

for i in range(Q):
    op = option[i]
    target_num = a[i]
    cnt = b[i]

    if op == 1 or op == 2:
        first = Node(next_num)
        nodes[next_num] = first
        curr = first
        for num in range(next_num + 1, next_num + cnt):
            nxt = Node(num)
            curr.next = nxt
            nxt.prev = curr
            curr = nxt
            nodes[num] = nxt
        last = curr
        next_num += cnt

        target = nodes[target_num]
        if op == 1:
            after = target.next
            target.next = first
            first.prev = target
            last.next = after
            if after is not None:
                after.prev = last
        else:
            before = target.prev
            last.next = target
            target.prev = last
            first.prev = before
            if before is not None:
                before.next = first

    else:
        target = nodes[target_num]
        prev_val = target.prev.data if target.prev is not None else -1
        next_val = target.next.data if target.next is not None else -1
        if prev_val == -1 or next_val == -1:
            out.append("-1")
        else:
            out.append(f"{prev_val} {next_val}")

print("\n".join(out))