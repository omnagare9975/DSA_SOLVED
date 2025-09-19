def LarGestElement(arr):
    
    MaxNum = 0
    for j in range(len(arr)):
        if MaxNum < arr[j]:
            MaxNum = arr[j]
    print(MaxNum)                     
    
    
    
    
    
    
    
    
if __name__ == '__main__':
    arr = [5 ,4 , 23 , 2 , 6]
    
    LarGestElement(arr)