def OccuranceOfNumber(arr , x):
    
    s = 0
    e = len(arr) - 1
    NumberCount = 0
    while s <= e:
        mid = s + (e - s) // 2
        if arr[mid] == x:
            NumberCount +=1
            s = mid +1
        else:
            e = mid -1
            
    return NumberCount
    
    
    
    
    
    
    
    
    
    
    
    
if __name__ == '__main__':
    arr = [ 2, 2 , 3 , 3 , 3 , 3 , 4]
    x = 3
    
    print(OccuranceOfNumber(arr ,x ))