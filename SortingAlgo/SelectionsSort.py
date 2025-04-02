

arr = [ 9 , 8 , 7 , 6 , 5 , 4 , 3 , 2 , 1]

for i in range(len(arr)):
    minIndex = i
    for j in range(i+1 , len(arr)):
        if arr[j] < arr[minIndex]:
            minIndex = j
    arr[i] , arr[minIndex] = arr[minIndex] , arr[i]
    
    
print(arr)

