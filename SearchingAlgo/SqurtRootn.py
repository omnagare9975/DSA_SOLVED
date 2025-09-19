import math


n = 36

s = 0

e = n

while s <= e:
    mid = s + (e - s) // 2
    val = mid * mid
    if val <= n:
        s = mid + 1
    else:
        e = mid - 1

print(e)

