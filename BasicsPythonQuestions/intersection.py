def intersection(a , b):
    inter = []
    for i in range(len(a)):
        for j in range(len(b)):
            if a[i] == b[j]:
                inter.append(a[i])
    return inter

a = [1 , 3  , 5 ,6]
b = [1 , 8 , 9 , 6]
print(intersection(a , b))