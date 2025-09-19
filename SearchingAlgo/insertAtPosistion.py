def insertTheElement(arr,target):
    n = len(arr)
    
    
    start =  0
    end = n - 1
    ans = 0
    
    while start <= end:
        mid =  start + (end - start ) // 2
        
        if arr[mid] >= target:
            ans = mid 
            end = mid - 1
            
        else:
            start = mid + 1
    return ans




if __name__ == '__main__':
    arr = [1 , 2, 3 ,5]
    target = 4
    insertTheElement(arr, target)
    
    
    
    
    
    
    
    
    
    
    
    
    
    
if __name__ == '__main__':
    
    arr = [ 1 , 2 , 3 , 5]
    insertTheElement(arr)