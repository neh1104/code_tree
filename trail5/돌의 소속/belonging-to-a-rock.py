import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
arr = [int(input()) for _ in range(N)]
queries = [tuple(map(int, input().split())) for _ in range(Q)]

# Please write your code here.

ls = [[0]*(N+1) for _ in range(3)]

for i in range(1, N+1):
    ls[arr[i-1]-1][i] += 1

for i in range(3):
    for j in range(1, N+1):
        ls[i][j] += ls[i][j-1]

#print(*ls, sep = '\n')

for a, b in queries:
    for i in range(3):
        print(ls[i][b]-ls[i][a-1], end = ' ')
    print()