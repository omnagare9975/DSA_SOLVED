n = 5

for i in range(n):  # Controls rows
    for j in range(n-i ):  # Prints leading spaces
        print("*", end=" ")
    
    # for j in range( 2 * i + 1):  # Prints stars in a pyramid shape
    #     if(j == 0 or j == i + 1 -1 ):
    #         print("*" , end=" ")
    for j in range(i*2 + 1):
        print(" ", end=" ")

    for j in range(n-i ):  # Prints leading spaces
        print("*", end=" ")
    print()  # Moves to the next line after each row

for i in range(n):
    for j in range(i+1):
        print("*" , end=" ")
    for j in range(2* n - 2 * i - 1):
        print(" " , end=" ")
    for j in range(i+1):
        print("*" , end=" ")
    print()