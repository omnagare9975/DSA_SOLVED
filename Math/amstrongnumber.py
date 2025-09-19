def isArmstrong( n):
        original = n
        x = len(str(n))
        ans = 0
        while n != 0:
            digit = n % 10
            ans = ans + digit**x 
            n = n // 10

            
        if (original == ans):
            return True
        else:
            return False
    
if __name__ == "__main__":
    n = 153
    print(isArmstrong(n))