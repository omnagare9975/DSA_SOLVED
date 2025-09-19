def Consicative_number(arr):
    neg = []
    pos = []
    
    result = []
    for i in arr:
        if i >= 0:
            pos.append(i)
        else:
            neg.append(i)
    i  = 0 
    j = 0     
    while i < len(pos) and j < len(neg):
        result.append(pos[i])
        result.append(neg[j])
        i+=1
        j+=1
        
    while i < len(pos):
        result.append(pos[i])
        i+=1
        
        
    while j < len(neg):
        result.append(pos[j])
        j+=1
        
    return result
        
    
    
    
    
    
    
    
if __name__ == '__main__':
    arr = [3,1,-2,-5,2,-4]

    print(Consicative_number(arr))