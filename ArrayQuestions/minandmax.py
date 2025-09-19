def minnum(arr):
    minimumsum = arr[0]
    for i in range(len(arr)):
        if minimumsum > arr[i]:
            minimumsum = arr[i]
    return minimumsum


def maxnum(arr):
    maxinum = arr[0]

    for i in range(len(arr)):
        if maxinum < arr[i]:
            maxinum = arr[i]
    return maxinum

if __name__ == '__main__':

    arr = [ 2 , 3 , 4 , 5]
    print(minnum(arr))
    print(maxnum(arr))
