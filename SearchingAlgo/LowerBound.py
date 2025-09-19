def LowerBound(arr,target):
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        mid = low + (high - low) // 2
        
        if arr[mid] > target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
            
            
    return len(arr)



if __name__ == '__main__':
    arr = [3,5,8,15,19]
    print(LowerBound(arr , 9))
    
