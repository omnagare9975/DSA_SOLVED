def reversenum(num):
    rev = 0
    while num!=0:
         
        digit = num % 10
        rev = (rev * 10) + digit
        num = num // 10
    return rev

if __name__ == '__main__':

    num = int(input("Enter a number: "))
    reversed_num = reversenum(num)
    if num == reversed_num:
        print(f"{num} is a palindrome.")
    else:
        print(f"{num} is not a palindrome.")
   
    print("Reversed number:", reversed_num)