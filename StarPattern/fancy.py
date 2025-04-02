n = 5
count = 5
for i in range(n):
    for j in range( n - i ):
        if j % 2 == 1:
            print("*" , end=" ")
        else:
            print(count ,end=" ")
    count-=1
    print()