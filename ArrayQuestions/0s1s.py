

def sort0s1(l1):
    low = 0
    hi = len(l1) - 1

    while low <= hi:
        if l1[low] == 0 and l1[hi] == 0:
            low += 1
        elif l1[low] == 1 and l1[hi] == 1:
            hi -= 1
        elif l1[low] == 1 and l1[hi] == 0:
            l1[low] , l1[hi] = l1[hi] , l1[low]
        else:
            low+=1
            hi-=1
    return l1

l1 = [1 , 1 , 0 , 0 , 1 , 0]
print(sort0s1(l1))