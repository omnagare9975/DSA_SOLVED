
def factor(n):
    fact = 1
    for i in range(2 , n+1):
        fact = fact * i
    return fact



if __name__ == '__main__':
    n = int(input("Enter a number: "))
    print(f"Factorial of {n} is: {factor(n)}")