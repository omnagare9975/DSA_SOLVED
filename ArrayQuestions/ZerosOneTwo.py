def ZerosOneTwo(arr):
    
    start = 0
    mid = 0
    end = len(arr) - 1
    
    while mid <= end:
        if arr[mid] == 0:
            arr[mid] , arr[start] = arr[start] , arr[mid]
            mid+=1
            start+=1
        elif arr[mid] == 1:
            mid+=1
        else:
            arr[mid] , arr[end] = arr[end] , arr[mid]
            end-=1
    
    return arr

    
    
if __name__ == '__main__':
    arr = [2, 2, 1, 0 , 0 , 1]
    print(ZerosOneTwo(arr))


    