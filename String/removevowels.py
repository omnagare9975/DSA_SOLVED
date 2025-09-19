def removeVowels(str1):
    wovels = "aeiou"
    
    NewString = ''
    
    for i in str1:
        if i in wovels:
            continue
        else:
            NewString += i
            
    return NewString
    
    
    
    
    
    
    
    
    
if __name__ ==  '__main__':
    str1 = "aezwiou"
    print(removeVowels(str1))