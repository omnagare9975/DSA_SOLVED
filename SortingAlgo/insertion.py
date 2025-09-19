def InsertionSort(arr):
    n = len(arr)
    
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:  # Fixed condition: j >= 0
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key

if __name__ == '__main__':
    arr = [5, 4, 3, 2, 1]
    InsertionSort(arr)  # Pass the array to the function
    print("Sorted array:", arr)
