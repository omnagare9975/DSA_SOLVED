

n = 8
flag = True

for i in range(2 , n):
    if n % i == 0:
        flag = False
        break
       
    



if (flag):
    print(f"The Number is Prime {flag}")
else:
    print(f"Not Prime")
