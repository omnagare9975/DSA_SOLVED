def negativenum(l1):
    start = 0
    end = len(l1) - 1
    while start <= end:

        if l1[start] < 0 and l1[end] < 0:
            start+=1
        elif l1[start] > 0 and l1[end] > 0:
            end-=1
        elif l1[start] > 0 and l1[end] < 0:
            l1[start] , l1[end] = l1[end] , l1[start]
            start+=1
            end-=1
        else:
            
            start+=1
            end-=1
    return l1   

l1 = [-1 , 9 , 3, -3 , -2 , -5,3 , 6, 4 ,3 , 6 ,3]

print(negativenum(l1))


