def rotateArray(arr, k):
    newArr = arr
    arr[:k] = reversed(newArr[:k])
    arr[k:] = reversed(newArr[:k])

    
    return arr
    
    
    
    
    
if __name__ == "__main__":
    arr = [1 , 2 , 3, 4,5]
    k = 3
    print(rotateArray(arr, k))