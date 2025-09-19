def printNumbers( n):
        if n == 0:
            return
        else:
            print(n)
            printNumbers(n-1)

if __name__ == '__main__':
    n = 5
    printNumbers(n)