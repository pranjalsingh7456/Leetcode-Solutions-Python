# def twisted_prime(n):
#     n1 = n
def prime(n1):
        
    c = 0
    for i in range(1,n1+1):
         if n1%i == 0:
            c = c +1
    print(c)
         
print(prime(5))