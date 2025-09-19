def LongestConsicattiveNumber(arr):
    if not arr:
        return 
    
    sorted_arry = sorted(arr)
    hightest = 0
    counter = 1
    
    for i in range(1, len(arr)):
        if sorted_arry[i] == sorted_arry[i-1]:
             continue
        elif sorted_arry[i] == sorted_arry[i-1] + 1:
            counter +=1
        else:
            hightest = max(counter , hightest)  
            counter = 0
    return hightest  
    
    
    
    
    
    
    
    
if __name__ == '__main__':
    arr = [100 , 300 , 1, 2, 3 , 4]
    print(LongestConsicattiveNumber(arr))