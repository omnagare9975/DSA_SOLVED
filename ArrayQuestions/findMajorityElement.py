def MajorityElement(arr):
    
    Majority = {}
    
    for i in arr:
        if i in Majority:
            Majority[i] +=1
        else:
            Majority[i] = 1
        
    for key , value in Majority.items():
        if value > int(len(arr)) // 2:
            return key
    
    
    
if __name__ == "__main__":
    arr = [7, 0, 0, 1, 7, 7, 2, 7, 7]
    
    print(MajorityElement(arr))
    