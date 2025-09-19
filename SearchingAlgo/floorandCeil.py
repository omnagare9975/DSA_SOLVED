def floreandCeil(arr , target):
    
    def ceil (arr , target):
        s = 0
        e = len(arr) - 1
        ans = 0
        while s <= e:
            mid = s + (e - s) // 2 
        
        
            if arr[mid] >= target:
                ans = mid
                e = mid - 1
            else:
                s = mid + 1
            
            
        return ans


    
    
    
    
    
    
    
    
if __name__ == '__main__':
    arr = [1 , 2 , 3 , 4, 5]
    target = 3
    print(floreandCeil(arr , target))