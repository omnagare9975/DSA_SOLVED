def findMaxConsecutiveOnes( nums):
        MaxCount = 0
        Result = []
    
        for i in range(len(nums)):
            
            if nums[i] == 0:
                MaxCount = 0
                
            else:
                MaxCount +=1
                
                
            Result.append(MaxCount)
        return max(Result)
    
    
    
if __name__ == '__main__':
    arr = [1,1,0,1,1,1]
    print(findMaxConsecutiveOnes(arr))
    
