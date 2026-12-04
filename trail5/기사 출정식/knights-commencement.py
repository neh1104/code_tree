N, M = map(int, input().split())
knight = list(map(int, input().split()))
call = [int(input()) for _ in range(M)]

# Please write your code here.

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

node = dict()
for i in knight:
    node[i] = Node(i)

for i in range(N):
    node[knight[i]].next = node[knight[(i-1)%N]]
    node[knight[i]].prev = node[knight[(i+1)%N]]

for c in call:
    print(node[c].prev.data, node[c].next.data)
    node[c].next.prev = node[c].prev
    node[c].prev.next = node[c].next