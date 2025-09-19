def KadhaneAlgo(arr):
    
    MaxSum = arr[0]
    CurrentSum = arr[0]
    for i in range(1, len(arr)):
        CurrentSum = max(arr[i] , CurrentSum + arr[i])
        MaxSum = max(CurrentSum , MaxSum)
        
    
    
    return MaxSum
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
if __name__ == '__main__':
    arr = [ 2, 3, -8, 7, -1, 2, 3]
    print(KadhaneAlgo(arr))