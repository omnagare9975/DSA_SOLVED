def findUniqueSingleElment(arr):
    singleMap = {}
    
    for i in arr:
        if i in singleMap:
            singleMap[i] +=1
        else:
            singleMap[i] = 1  
        
    for key , value in singleMap.items():
        if value == 1:
            return key
    
    
    
    
    
    
    
    
    
    
    
    
if __name__ == '__main__':
    arr = [4,1,2,1,2]
    print(findUniqueSingleElment(arr))