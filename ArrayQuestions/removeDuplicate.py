def RemoveDuplicate(arr):
    unique = set()
    count = 0
    for i in arr:
        if i in unique:
            pass
        else:
            unique.add(i)
            count +=1
    
    print(count)
    
    
if __name__ == "__main__":
    arr = [1,1,2]
    RemoveDuplicate(arr)