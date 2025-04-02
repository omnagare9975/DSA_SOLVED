
def unique(arr):
    l1 = []
    for i in range(len(arr)):
        l1 = l1 ^ arr[i]

    return l1






if __name__ == '__main__':
    arr = [ 9, 9 , 5 , 5 , 2 , 1]
    print(unique(arr))

