






def revserfuncation(l1):
    s = 0
    e = len(l1) - 1


    while s < e:
        l1[s] , l1[e] = l1[e] , l1[s]
        s+=1
        e-=1

    return l1
    



if __name__ == '__main__':
   l1 = [ 1 , 2 , 3 , 4]
   result = revserfuncation(l1)
   print(result)