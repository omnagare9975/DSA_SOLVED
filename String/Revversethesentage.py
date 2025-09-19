def reverseWords(s) -> str:
        newArray = ""
        revsed_string = s[::-1]
        
       

        for i in revsed_string:
            if i == " ":
                newArray += " "
            newArray +=i

        words = newArray.split()
        print(words)
        reversed_words = [word[::-1] for word in words]
        print(newArray)
        print(reversed_words)
        result = " ".join(reversed_words)
        
        
        return result
        
        
        
if __name__ ==  '__main__':
    s = 'the sky is blue'
    print(reverseWords(s))