import sys

input = sys.stdin.readline

n, q = map(int, input().split())
points = list(map(int, input().split()))
ranges = [tuple(map(int, input().split())) for _ in range(q)]

# Please write your code here.

s = [0]*(1000002)
for i in points:
    s[i] += 1
MAX = max(points)

for i in range(MAX+1):
    s[i] += s[i-1]

#print(*s)
for st, ed in ranges:
    if st > MAX:
        print(0)
        continue
    ed = min(ed, MAX)
    print(s[ed]-s[st-1])