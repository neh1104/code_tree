N = int(input())
B = [input() for _ in range(N)]

# Please write your code here.

pref = [[0]*(N+1) for _ in range(3)]

#0은 주먹, 1은 가위, 2는 보
for i in range(1, N+1):
    for j in range(3):
        pref[j][i] = pref[j][i-1]
    b = B[i-1]
    if b == 'H':
        pref[2][i] += 1
    elif b == 'S':
        pref[0][i] += 1
    else:
        pref[1][i] += 1
#print(*pref, sep = '\n')

MAX = 0
for i in range(3):
    for j in range(1, N+1):
        for k in range(3):
            if i == k:
                continue
            now = pref[i][j]+pref[k][N]-pref[k][j]
            MAX = max(MAX, now)
print(MAX)