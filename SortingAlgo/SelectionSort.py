def SelectionSort(arr):
    for i in range(len(arr)):
        minIndex = i
        for j in range(i+1 , len(arr)):
            if arr[minIndex] > arr[j]:
                minIndex = j  
        arr[minIndex] , arr[i] = arr[i] , arr[minIndex]
    return arr




if __name__ == "__main__":
    arr = [5 , 23 , 1, 5 , 9 , 3]
    
    print(SelectionSort(arr))
    
  