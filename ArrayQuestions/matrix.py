def matrixzero(arr):
    result = []
    for i in range(len(arr)):
        row = []
        for j in range(len(arr[0])):
             row.append(arr[i][j])
        result.append(row)
    return result
        
        
    
    
    
    
    
    
    
if __name__ == '__main__':
    arr = [[1,1,1],[1,0,1],[1,1,1]]
    print(matrixzero(arr))