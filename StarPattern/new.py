n = 5

for i in range(n):
    for j in range(i + 1):
        char = chr(69 - j)  # Convert number to corresponding alphabet (A=65 in ASCII)
        print(char, end=" ")
    print()




