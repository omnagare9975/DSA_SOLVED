def removeduplicate(l1):
    arr = []
    for i in range(len(l1)):
        if i not in arr:
            arr.append(l1[i])
    return arr






if __name__ == "__main__":
    l1 = [ 1 , 1 , 2 ,3 , 4 , 5 ,6 ,7]
    print(removeduplicate(l1))

         
            