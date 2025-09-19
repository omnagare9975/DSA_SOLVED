def factorial(n):
    fact = 1
    for i in range(2 , n+1):
        fact = fact * i
    return fact




def ncr(n ,r ):
    r = n - 1
    return factorial(n) // (factorial(r) * factorial(n - r))





if __name__ == '__main__':
    

    n = int(input("Enter the value of n: "))
    r = int(input("Enter the value of r: "))
    print(f"The value of {n}C{r} is: {ncr(n, r)}")
