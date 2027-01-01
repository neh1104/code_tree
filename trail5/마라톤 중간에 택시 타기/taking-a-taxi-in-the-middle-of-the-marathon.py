n = int(input())
points = [tuple(map(int, input().split())) for _ in range(n)]
x = [p[0] for p in points]
y = [p[1] for p in points]

# Please write your code here.

L = [0 for _ in range(n)]
R = [0 for _ in range(n)]

for i in range(n-1):
    L[i+1] = abs(x[i]-x[i+1])+abs(y[i]-y[i+1])+L[i]
    R[n-i-2] = abs(x[n-i-1]-x[n-i-2])+abs(y[n-i-1]-y[n-i-2])+R[n-i-1]
#print(*L)
#print(*R)
MIN = float('inf')
for i in range(1, n-1):
    MIN = min(MIN, L[i-1]+R[i+1]+abs(x[i+1]-x[i-1])+abs(y[i+1]-y[i-1]))
print(MIN)