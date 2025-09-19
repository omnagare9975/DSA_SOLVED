def swap(arr ,  s , e):

    temp = arr[s]
    arr[s] = arr[e]
    arr[e] = temp

def sort01(arr):
    s = 0
    e = len(arr) - 1
    while s < e :
        if arr[s] == 0 and arr[e] == 1:
            s +=1
            e -=1
        elif arr[s] == 0 :
            s += 1
        elif arr[e] == 1 :
            e -= 1
        else:
            
            
            

            

            
    