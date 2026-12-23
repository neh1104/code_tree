import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
arr = [int(input()) for _ in range(N)]
queries = [tuple(map(int, input().split())) for _ in range(Q)]

# Please write your code here.

prefix = [[0] * 4 for _ in range(N + 1)]

for i in range(1, N + 1):
    prefix[i][1] = prefix[i - 1][1]
    prefix[i][2] = prefix[i - 1][2]
    prefix[i][3] = prefix[i - 1][3]
    prefix[i][arr[i - 1]] += 1

for a, b in queries:
    c1 = prefix[b][1] - prefix[a - 1][1]
    c2 = prefix[b][2] - prefix[a - 1][2]
    c3 = prefix[b][3] - prefix[a - 1][3]
    print(c1, c2, c3)