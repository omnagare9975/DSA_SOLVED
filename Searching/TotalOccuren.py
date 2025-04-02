arr = [5,7,7,8,8,10]

target = 7
counter = 0
s = 0
e = len(arr) - 1

while s <= e:
    mid = s + ( e - s )  // 2
    if arr[mid] == target:
        counter +=1
        e = mid - 1
    elif arr[mid] < target:
        s = mid + 1
    else:
        e  = mid - 1

s = 0
e = len(arr) - 1
while s <= e:
    mid = s + ( e - s )  // 2
    if arr[mid] == target:
        counter +=1
        s = mid + 1
    elif arr[mid] < target:
        s = mid + 1
    else:
        e  = mid - 1

print(counter)   