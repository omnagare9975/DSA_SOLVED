def zerosone(arr):
    s = 0
    e = len(arr) - 1 

    while s < e:

        while arr[s] == 0 and s < e:
            s+=1
        while arr[e] == 1 and s < e:
            e-=1
        
        if s < e:
            arr[s] , arr[e] = arr[e] , arr[s]
            s+=1
            e-=1
        
    return arr


if __name__ == '__main__':
    arr = [1 , 0 , 0 , 1 ,0 , 0]
    print(zerosone(arr))