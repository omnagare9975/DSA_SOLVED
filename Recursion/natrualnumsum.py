
def printSumNatrual(n,count=1,sum=0):
    
    if count > n:
        print(sum)
        return
    else:
        sum = sum + count
        printSumNatrual(n,count+1,sum)
       
    
    
    
    
if __name__ == "__main__":
    n = 4
    printSumNatrual(n)
    
   
          