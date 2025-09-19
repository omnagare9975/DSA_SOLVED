def fibonachii(n):
    if n == 0:
        return 0
    if  n == 1:
        return 1
    else:
       return fibonachii(n-1) + fibonachii(n-2)
    
    
    
    
if __name__ == '__main__':
    n = 10
    for i in range(n):
        print(fibonachii(i) , end=' ')
    