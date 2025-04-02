arr = [3,4,5,1]


s    = 0
e = len(arr) -1
index = -1
while s < e:
    mid = s + (e - s) // 2
    
    LeftMax = max(arr[:mid])
    rightMax = max(arr[mid:])
    
    if arr[mid] > arr[LeftMax] and arr[mid] > arr[rightMax]:
        index = mid       
    else:
        s +=1
print(index)  