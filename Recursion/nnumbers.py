

def printNumbers(n , count=1):
    
    if count > n:
        return
    else:
        print(count)
        printNumbers(n , count+1)
          
          
if __name__ == '__main__':
    n = 5
    printNumbers(n)