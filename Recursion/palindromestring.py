import re
def stringPalindrome(str1, n,result=''):
    
    
    if n == 0:
        if result == str1:
            print('Palindrome')
        else:
            print('Not Palindrome')
        return 
    else:
        result += str1[n-1]
        
        stringPalindrome(str1 , n-1 , result)
    
    
    
    
    
    
if __name__ == '__main__':
    str1 = "A man, a plan, a canal: Panama"
    str2 = re.sub(r'[^A-Za-z]', '', str1).lower()
    string1 = len(str2)
    stringPalindrome(str2 , string1)