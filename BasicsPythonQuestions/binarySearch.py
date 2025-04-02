
def BinarySearch(arr):
    s = 0
    e = len(arr) - 1
 
    mid = s + (e - s) // 2

    if (arr[mid] == target):
        return mid
    elif (arr[mid] < target):
        s = mid + 1
    else:
        e = mid - 1
    
    return -1


arr = [56 , 32 , 65 , 32 , 77]
target = 65

result = BinarySearch(arr)

print(result)



