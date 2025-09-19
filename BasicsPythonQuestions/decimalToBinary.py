


def decimalToBinary(n):
    binarynum = 0
    i = 0
    while n > 0:
        
        bit = n % 2 
        binarynum = bit * pow(10,i) + binarynum
        n = n // 2
        i+=1
        
    return binarynum



if __name__ == '__main__':
    print(decimalToBinary(5))



