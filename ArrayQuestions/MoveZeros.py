def moveZeroes( nums):
    Result = []
    count = 0
    for i in nums:
        if i == 0:
            count +=1
        else:
            Result.append(i)
    for j in range(count):
        Result.append(0)
    
    return Result
    
    
    

if __name__ == '__main__':
    arr = [1 , 0 , 2 , 0, 4]
    print(moveZeroes(arr))