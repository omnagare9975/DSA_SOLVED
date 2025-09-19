def SortZeroOneTwo(arr):
    CountZero = 0
    CountOne = 0
    CountTwo = 0
    
    for i in arr:
        if i == 0:
            CountZero +=1
        elif i == 1:
            CountOne +=1
        else:
            CountTwo +=1
            
            
    for j in range(CountZero):
        arr[j] = 0
    for k in range(CountZero , CountZero + CountOne):
        arr[k] = 1
    for d in range(CountZero + CountOne , len(arr)):
        arr[d] = 2
        
    return arr
    
    
    
    
    
    
    
    
    
    
if __name__ == "__main__":
    
    arr = [2,0,2,1,1,0]
    
    print(SortZeroOneTwo(arr))