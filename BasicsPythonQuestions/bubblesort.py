def swap(arr, i, j):
    temp = arr[i]
    arr[i] = arr[j]
    arr[j] = temp

def sortedinAscending(arr):
    for outside in range(len(arr)):
        temp = outside
        for inside in range(outside + 1, len(arr)):
            if arr[temp] > arr[inside]:
                temp = inside
        # Swap the smallest element found with the current element
        swap(arr, outside, temp)

arr = [9, 2, 5, 3, 6, 3]
print("Original Array:", arr)

sortedinAscending(arr)
print("Sorted Array in Ascending Order:", arr)
