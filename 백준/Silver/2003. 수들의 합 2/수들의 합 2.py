n, m = map(int, input().split())
a = list(map(int, input().split()))

l = r = cur_sum = ans = 0

while r < n or cur_sum >= m:
    if cur_sum >= m:
        cur_sum -= a[l]
        l += 1
    else:
        cur_sum += a[r]
        r += 1

    if cur_sum == m:
        ans += 1

print(ans)