

def Fibonachii(a, b , n):


    for _ in range(1 , n):
        c = a + b
        print(a,end=" ")
        a = b
        b = c
      



                




if __name__ == '__main__':
    Fibonachii(0 , 1 , 10)
