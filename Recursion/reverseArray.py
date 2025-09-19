def ReverseArray(arr,n,result = []):
    if n == 0:
        print(result)
        return 1
    result.append(arr[n-1])
    ReverseArray(arr,n-1,result)
    
    
    
        
        
if __name__ == "__main__":
    arr  = [1, 2, 3 , 4,5]
    n = len(arr)
    ReverseArray(arr, n)
    