def BubbleSortAlgo(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

if __name__ == "__main__":
    arr = [5, 54, 23, 1, 2, 3]
    BubbleSortAlgo(arr)
    print(arr)
