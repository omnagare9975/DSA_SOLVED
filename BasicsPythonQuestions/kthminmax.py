def kthmin( arr):
    minimum = arr[0]

    for i in range(len(arr)):
        if arr[i] < minimum:
            minimum = i
    return minimum




if __name__ == '__main__':
    arr = [46 , 32 , 5 , 2 , 1]

    print(kthmin(arr))

