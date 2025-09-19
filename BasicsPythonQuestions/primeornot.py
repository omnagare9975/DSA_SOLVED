def primeofnot(n):
    for i in range(2 , n):
        if n % i == 0:
            return False
        
    return True
 

if __name__ == '__main__':
    n = int(input("Enter a number: "))
    if primeofnot(n):
        print(f"{n} is a prime number.")
    else:
        print(f"{n} is not a prime number.")