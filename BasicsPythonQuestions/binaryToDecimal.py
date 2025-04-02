



def decimalToBinary(n):
    i = 0
    ans = 0
    while n:
        bit = n % 10 
        ans =  ans + bit * pow(2 , i)
        n = n // 10
        i+=1
    return ans



if __name__ == '__main__':
    n = 101
    print(decimalToBinary(n))

