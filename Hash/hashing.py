def frequencyArray(array, arr):
    
    max_val = max(array)
    freq = [0] * (max_val + 1)
    
    for num in array:
        freq[num] +=1
        
    
    for i in arr:
        print(freq[i])













if __name__ == "__main__":
    array = [1 , 2, 3, 2, 5 , 1]
    
    
    arr = list(map(int, input("Enter elements: ").split()))
    frequencyArray(array ,arr )