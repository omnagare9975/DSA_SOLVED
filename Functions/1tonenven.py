

def onetoneven(n):
    for i in range(1,n+1):
        if i % 2 == 0:
            print(i , end=" ")


if __name__ == '__main__':
    n = 20
    onetoneven(n)
