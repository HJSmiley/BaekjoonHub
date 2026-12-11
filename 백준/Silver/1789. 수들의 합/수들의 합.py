s = int(input())
cur = 0
n = 1

while cur < s:
    cur += n
    n += 1

if cur > s:
    print(n - 2)
else:
    print(n - 1)