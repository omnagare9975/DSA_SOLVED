def LarGestElement(arr):
    largestArray = []
    MaxNum = 0
    index = 0
    for j in range(len(arr)):
        if MaxNum < arr[j]:
            MaxNum = arr[j]
            index = j
            
    arr.pop(index)
    
    MaxNum2 = 0
    index2 = 0
    for j in range(len(arr)):
        if MaxNum2 < arr[j]:
            MaxNum2 = arr[j]
            index2 = j
    
    print('Second largeest ' , MaxNum2)
        
    
    
    
    
    
    
    
    
    
if __name__ == '__main__':
    arr = [5 ,4 , 23 , 2 , 6 , 25]
    
    LarGestElement(arr)
    