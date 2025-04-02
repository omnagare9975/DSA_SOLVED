def binary(n):
    ans = ""
    while(n!=0):
        
        if n & 1:
            ans =  "1" + ans
        else:
            ans = "0" + ans
        
        n = n >> 1
    return ans










if __name__ == '__main__':
    n = int(input("Enter the Digit:- "))
    print(binary(n))


