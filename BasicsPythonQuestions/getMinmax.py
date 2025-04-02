def maxElement(arr):
    max = 0

    for i in range(len(arr)):
        if arr[i] > max:
            max = arr[i]

    return max

arr = [2 , 3 , 4 , 5 ,90]

print(maxElement(arr))
