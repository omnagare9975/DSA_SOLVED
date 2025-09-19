


def revesernum(list1):
    s = 0
    e = len(list1) - 1
    while s < e:
        temp = list1[s]
        list1[s] = list1[e]
        list1[e] = temp

        s += 1
        e -= 1
    return revesernum


list1 = [ 8 , 7 ,6 ,5 ,4 ,3 , 2, 1]
revesernum(list1)

for i in range(len(list1)):
    print(f"Num :- {list1[i]}")


