def GetPalindrome(str1):
    sample = str1[::-1]

    if str1 == sample:
        return 'Palindrome'
    else:
        return 'Not Palindroem'
    



str1 = 'mami'
print(GetPalindrome(str1))



