def floreandCeil(arr , target):
    s = 0
    e = len(arr) - 1
    ans = -1
    while s <= e:
        mid = s + (e - s) // 2 
        
        
        if arr[mid] <= target:
            ans = arr[mid]
            s = mid + 1
        else:
            e = mid - 1
            
            
    return ans


    
    
    
    
    
    
    
    
if __name__ == '__main__':
    arr = [1 , 2 , 3 , 4, 5]
    target = 3
    print(floreandCeil(arr , target))