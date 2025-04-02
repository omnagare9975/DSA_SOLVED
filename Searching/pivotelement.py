arr = [7,9,1,2, 3]

s = 0
e = len(arr) - 1

while s < e:
    mid = s + (e - s) // 2
    
    if arr[mid] >= arr[0]:
        s = mid +1
    else:
        e = mid 
        
print(s)