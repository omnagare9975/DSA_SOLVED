n = 5

for i in range(n):
    # First row prints 1 to n
    if i == 0:
        for j in range(1, n + 1):
            print(j, end=" ")
    else:
        print(i + 1, end=" ")  # First number of each row

        for j in range(n - i - 2):
            print(" " , end=" ")

        if i < n - 1:
            print(5 , end=" ")  
    print()