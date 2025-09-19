
l1 = [62 , 24 , 55 , 66]
#print(max(l1))
def newuse(l1):
    min = l1[0]

    for i in range(len(l1)):
        if min < l1[i]:
            min = l1[i]

    return min


print(newuse(l1))


    






    
