
def linearSearch( arr , target):
    for i in range(len(arr)):
        if  arr[i] == target:
            return i
    
    return -1
    

arr = [54 , 322 , 12 , 98]
target = 54

result = linearSearch(arr , target)

if(result != -1):
    print(f" This is The Index - {result} ")


