def swap(arr , s , e):
    temp = arr[s]
    arr[s] = arr[e]
    arr[e] = temp

def revsernum(arr):
    s = 0
    e = len(arr) - 1

    while s <=  e:
        swap(arr, s, e)
        s += 1
        e -= 1
    return arr





if __name__ == '__main__' :
    arr = [1, 2, 3, 4, 5]
    print(revsernum(arr))

