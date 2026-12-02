import sys
input = lambda: sys.stdin.readline().rstrip()

n, m = map(int, input().split())
lst = []
for _ in range(n):
    lst.append(list(map(int, input().split())))

k = int(input())
for _ in range(k):
    i, j, x, y = map(int, input().split())
    i -= 1; j -= 1; x -= 1; y -= 1
    sum = 0

    for a in range(i, x + 1):
        for b in range(j, y + 1):
            sum += lst[a][b]

    print(sum)