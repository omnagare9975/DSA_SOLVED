def SetTheMatrix(nums):
    
    
    row = []
    col = []
    
    for i in range(len(nums)):
        for j in range(len(nums[i])):
            if nums[i][j] == 0:
                row.append(i)
                col.append(j)
       
    
    for r in row:
        for j in range(len(nums[r])):
            nums[r][j] = 0
    
    for c in col:
        for k in range(len(nums)):
            nums[k][c] = 0
        
    return nums
    
    
    
    
    
    
if __name__ == '__main__':
    
    nums = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
    print(SetTheMatrix(nums))