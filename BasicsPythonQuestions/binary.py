def numtoBinary(n):
    ans = 0
    i = 0
    while n > 0:
        bit = n % 2
        ans = (bit * pow(10, i)) + ans
        n = n >> 1
        i += 1
    return ans

if __name__ == '__main__':
    n = 5
    print(numtoBinary(n))
