def ReverseInteger(x):

    sing = -1 if x < 0 else 1
    x = abs(x)
    ans = 0 
    while x != 0:
        digit = x % 10
        ans = ans * 10 + digit
        x = x // 10
    
    ans *=sing
    
    
    return ans



if __name__ == '__main__':
    x = 121
    print(ReverseInteger(x))

