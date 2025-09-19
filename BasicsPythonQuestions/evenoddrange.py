def evenodd(n):
    l1 = []
    for i in range(2, n+1):
        if i % 2 == 0:
            l1.append(i)

    l1.reverse()   
    return l1

if __name__ == '__main__':
    n = 10
    print(evenodd(n))