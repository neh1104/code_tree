n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.

L = [0 for _ in range(n)]
R = [0 for _ in range(n)]
L[0] = arr[0]
R[n-1] = arr[n-1]
for i in range(1, n):
    L[i] = L[i-1]
    R[n-i-1] = R[n-i]

    if L[i] < arr[i]:
        L[i] = arr[i]

    if R[n-i-1] < arr[n-i-1]:
        R[n-i-1] = arr[n-i-1]
#print(*L)
#print(*R)
MAX = 0
for i in range(2, n-2):
    now = arr[i]+L[i-2]+R[i+2]
    MAX = max(MAX, now)
print(MAX)