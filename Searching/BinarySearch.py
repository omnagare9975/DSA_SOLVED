arr = [1 , 2 , 3 , 4 ,5]
target = 4


s = 0
e = len(arr) - 1

while s <= e:
    mid = s + ( e - s )  // 2
    if arr[mid] == target:
        print(mid)
        break
    elif arr[mid] < target:
        s = mid + 1
    else:
        e  = mid - 1


        